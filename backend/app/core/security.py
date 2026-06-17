import hashlib
import os
import binascii


def hash_password(password: str) -> str:
    salt = os.urandom(16)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        100000
    )

    return binascii.hexlify(salt).decode() + ":" + binascii.hexlify(password_hash).decode()


def verify_password(plain_password: str, stored_password: str) -> bool:
    salt_hex, hash_hex = stored_password.split(":")

    salt = binascii.unhexlify(salt_hex)
    stored_hash = binascii.unhexlify(hash_hex)

    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        plain_password.encode("utf-8"),
        salt,
        100000
    )

    return new_hash == stored_hash