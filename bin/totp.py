
#!/usr/bin/env python3

import base64
import hashlib
import hmac
import struct
import time

def generate_totp(secret, digits=6, period=30):
    key = base64.b32decode(secret.upper())
    counter = int(time.time()) // period

    message = struct.pack(">Q", counter)

    digest = hmac.new(
        key,
        message,
        hashlib.sha1
    ).digest()

    offset = digest[-1] & 0x0f

    code = struct.unpack(
        ">I",
        digest[offset:offset + 4]
    )[0] & 0x7fffffff

    return str(code % (10 ** digits)).zfill(digits)


secret = "WC7HOLJXD7D5Y3N3"

print(generate_totp(secret))
