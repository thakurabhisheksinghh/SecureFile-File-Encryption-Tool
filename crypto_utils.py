
import os
import struct

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidTag


# Encryption configuration
KEY_SIZE = 32
SALT_SIZE = 16
NONCE_SIZE = 12
ITERATIONS = 600_000

MAGIC = b"SECFILE1"


def derive_key(password, salt):
    """Derive a 256-bit encryption key from the password."""

    if not isinstance(password, str) or not password:
        raise ValueError("A valid password is required.")

    if len(password) < 12:
        raise ValueError("Password must contain at least 12 characters.")

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=KEY_SIZE,
        salt=salt,
        iterations=ITERATIONS
    )

    return kdf.derive(password.encode("utf-8"))


def encrypt_file_data(file_data, password):
    """Encrypt file bytes using AES-256-GCM."""

    salt = os.urandom(SALT_SIZE)
    nonce = os.urandom(NONCE_SIZE)

    key = derive_key(password, salt)

    aesgcm = AESGCM(key)

    header = MAGIC + salt + nonce

    encrypted_data = aesgcm.encrypt(
        nonce,
        file_data,
        header
    )

    return header + encrypted_data


def decrypt_file_data(encrypted_data, password):
    """Decrypt and authenticate an encrypted file."""

    header_size = len(MAGIC) + SALT_SIZE + NONCE_SIZE

    if len(encrypted_data) < header_size + 16:
        raise ValueError("Invalid or incomplete encrypted file.")

    magic = encrypted_data[:len(MAGIC)]

    if magic != MAGIC:
        raise ValueError("Unsupported encrypted file format.")

    salt_start = len(MAGIC)
    nonce_start = salt_start + SALT_SIZE

    salt = encrypted_data[salt_start:nonce_start]
    nonce = encrypted_data[nonce_start:header_size]

    header = encrypted_data[:header_size]
    ciphertext = encrypted_data[header_size:]

    key = derive_key(password, salt)

    aesgcm = AESGCM(key)

    try:
        return aesgcm.decrypt(
            nonce,
            ciphertext,
            header
        )
    except InvalidTag:
        raise ValueError(
            "Decryption failed: incorrect password or file tampering detected."
        )
