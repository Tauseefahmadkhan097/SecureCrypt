"""
SecureCrypt
Encryption Engine

Author: Tauseef Ahmad
"""

from pathlib import Path
from cryptography.fernet import Fernet

from core.constants import (
    MAGIC,
    VERSION,
)

from core.utils import generate_salt

from core.key_manager import derive_key

from core.file_handler import output_encrypt_path

from core.logger import logger


def encrypt_file(file_path: str, password: str) -> Path:
    """
    Encrypt a file using Fernet (AES-256).

    Parameters
    ----------
    file_path : str
        Path to the input file.

    password : str
        User password.

    Returns
    -------
    Path
        Encrypted file path.
    """

    file_path = Path(file_path)

    salt = generate_salt()

    key = derive_key(password, salt)

    cipher = Fernet(key)

    with open(file_path, "rb") as file:
        plaintext = file.read()

    ciphertext = cipher.encrypt(plaintext)

    output = output_encrypt_path(file_path)

    with open(output, "wb") as file:

        file.write(MAGIC)

        file.write(VERSION.to_bytes(1, "big"))

        file.write(salt)

        file.write(ciphertext)

    logger.info("Encrypted : %s", file_path.name)

    return output
