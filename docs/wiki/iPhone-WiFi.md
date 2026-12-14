# Pull readings from Health Assistant

Install the iOS build containing Observatory sharing. Use the same private IPv4 Wi-Fi network on both devices. Guest networks that isolate clients will prevent pairing.

From the Observatory checkout on your Mac, run the following commands.

```sh
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python src/server.py --port 8083
```

Open [the local viewer](http://127.0.0.1:8083/static/iphone.html). On iPhone, sync Apple Health in Health Assistant, open Privacy Center and tap **Start sharing readings**. Allow Local Network access. Enter the full address, port and secret shown on the phone into the private code field. Tap **Pull readings**. Use **Refresh readings** during the session. No file transfer is needed.

Keep Privacy Center visible. Leaving the screen, locking the phone or waiting ten minutes ends sharing. A new session generates a new code. Anyone with that code and network access can retrieve the measurements until the session ends. Use **Clear readings** on the Mac to clear the current display and code. Stopping sharing on iPhone prevents new requests but does not erase a snapshot already received.

The iPhone sends a full snapshot of stored HealthMeasurement records, including source, device and metadata fields. Other records such as visit notes, medications and conversations are excluded. The viewer holds the snapshot in memory separately from the demo database. Each pull replaces the previous snapshot. The maximum encrypted response size is 64 MiB. No background sync or persistent pairing is implemented.

The phone challenges the client with 32 random bytes. The client proves knowledge of the random 128-bit session secret with HMAC-SHA256. CryptoKit encrypts each response using AES-GCM with the challenge as authenticated data. The local Python client checks the authentication tag before parsing. This prototype still needs testing on a physical iPhone and independent security review.
