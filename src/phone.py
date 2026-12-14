"""Pull a single authenticated Health Assistant snapshot over local Wi-Fi."""
import hmac
import ipaddress
import json
import socket
import time

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

LAN = tuple(map(ipaddress.ip_network, ('10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16')))


def pull(code):
    address, secret = code.split()
    host, port = address.split(':')
    ip = ipaddress.IPv4Address(host)
    key = bytes.fromhex(secret)
    if not any(ip in network for network in LAN) or len(key) != 16 or not 1024 <= int(port) <= 65535:
        raise ValueError()
    with socket.create_connection((str(ip), int(port)), timeout=5) as stream:
        return receive(stream, key)


def receive(stream, key):
    deadline = time.monotonic() + 20

    def read(size):
        stream.settimeout(max(0.001, deadline - time.monotonic()))
        if time.monotonic() >= deadline:
            raise TimeoutError()
        return stream.recv(size)

    challenge = b''
    while len(challenge) < 32:
        chunk = read(32 - len(challenge))
        if not chunk:
            raise ValueError()
        challenge += chunk
    stream.sendall(hmac.digest(key, challenge, 'sha256'))
    packet = bytearray()
    while True:
        chunk = read(65536)
        if not chunk:
            break
        packet.extend(chunk)
        if len(packet) > 64 * 1024 * 1024:
            raise ValueError()
    clear = AESGCM(key).decrypt(bytes(packet[:12]), bytes(packet[12:]), challenge)
    result = json.loads(clear)
    if result['format'] != 'io.buildly.healthassistant.export' or result['formatVersion'] != 1:
        raise ValueError()
    return {field: result[field] for field in ('format', 'formatVersion', 'isDemoData', 'healthMeasurements')}
