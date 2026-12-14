import hmac
import json
import socket
import unittest
from unittest.mock import patch
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag
from src import phone, server


class PhoneTests(unittest.TestCase):
    def test_snapshot(self):
        key = bytes(range(16))
        challenge = bytes(range(32))
        nonce = bytes(range(12))
        record = dict(format='io.buildly.healthassistant.export', formatVersion=1,
                      isDemoData=True, healthMeasurements=[], notes=['private'])
        payload = nonce + AESGCM(key).encrypt(nonce, json.dumps(record).encode(), challenge)
        with self.subTest('authenticated'):
            sender, receiver = socket.socketpair()
            with sender, receiver:
                sender.sendall(challenge + payload)
                sender.shutdown(socket.SHUT_WR)
                self.assertNotIn('notes', phone.receive(receiver, key))
                self.assertEqual(sender.recv(32), hmac.digest(key, challenge, 'sha256'))
        sender, receiver = socket.socketpair()
        with sender, receiver:
            sender.sendall(challenge + payload)
            sender.shutdown(socket.SHUT_WR)
            with self.assertRaises(InvalidTag):
                phone.receive(receiver, bytes(16))

    def test_local_only(self):
        client = server.create_app().test_client()
        url = 'http://127.0.0.1:8083/api/iphone'
        with patch.object(server, 'pull', return_value={}) as pull:
            for origin in ['https://example.org', 'null']:
                self.assertEqual(client.post(url, data='test', content_type='text/plain',
                                             headers={'Origin': origin}).status_code, 403)
            pull.assert_not_called()
            self.assertEqual(client.post(url, data='test', content_type='text/plain',
                                         headers={'Origin': 'http://127.0.0.1:8083'}).status_code, 200)

    def test_non_lan_address(self):
        with self.assertRaises(ValueError):
            phone.pull('8.8.8.8:5000 ' + 'ab'*16)
