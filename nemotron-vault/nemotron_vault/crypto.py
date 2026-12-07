"""Cryptographic primitives: AES-256-GCM encryption and PBKDF2 key derivation."""

from __future__ import annotations

import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidTag

SALT_SIZE = 16
NONCE_SIZE = 12
ITERATIONS = 200_000


def derive_key(password: str, salt: bytes) -> bytes:
    """Derive a 256-bit key from *password* and *salt* using PBKDF2-HMAC-SHA256."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=ITERATIONS,
    )
    return kdf.derive(password.encode("utf-8"))


def encrypt(key: bytes, plaintext: str) -> bytes:
    """Encrypt *plaintext* with AES-256-GCM. Returns nonce + ciphertext + tag."""
    aesgcm = AESGCM(key)
    nonce = os.urandom(NONCE_SIZE)
    return nonce + aesgcm.encrypt(nonce, plaintext.encode("utf-8"), None)


def decrypt(key: bytes, token: bytes) -> str:
    """Decrypt a token produced by *encrypt*. Returns the original plaintext."""
    aesgcm = AESGCM(key)
    nonce = token[:NONCE_SIZE]
    ciphertext = token[NONCE_SIZE:]
    plaintext = aesgcm.decrypt(nonce, ciphertext, None)
    return plaintext.decode("utf-8")


__all__ = ["derive_key", "encrypt", "decrypt", "SALT_SIZE", "NONCE_SIZE", "ITERATIONS", "InvalidTag"]
