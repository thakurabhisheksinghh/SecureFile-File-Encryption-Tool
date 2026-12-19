
import unittest

from crypto_utils import (
    encrypt_file_data,
    decrypt_file_data
)


class TestEncryption(unittest.TestCase):

    def setUp(self):
        self.original_data = (
            b"This is a confidential test file "
            b"for SecureFile encryption."
        )
        self.password = "SecureFile@2026Test"

    def test_encryption_and_decryption(self):
        encrypted = encrypt_file_data(
            self.original_data,
            self.password
        )

        decrypted = decrypt_file_data(
            encrypted,
            self.password
        )

        self.assertNotEqual(encrypted, self.original_data)
        self.assertEqual(decrypted, self.original_data)

    def test_wrong_password(self):
        encrypted = encrypt_file_data(
            self.original_data,
            self.password
        )

        with self.assertRaises(ValueError):
            decrypt_file_data(
                encrypted,
                "WrongPassword@123"
            )

    def test_tampered_file(self):
        encrypted = bytearray(
            encrypt_file_data(
                self.original_data,
                self.password
            )
        )

        encrypted[-1] ^= 1

        with self.assertRaises(ValueError):
            decrypt_file_data(
                bytes(encrypted),
                self.password
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
