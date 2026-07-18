"""
SecureCrypt
Decryption Engine
"""

from pathlib import Path

from cryptography.fernet import (
    Fernet,
    InvalidToken,
)

from core.constants import (
    MAGIC,
    VERSION,
    SALT_SIZE,
)

from core.key_manager import derive_key

from core.file_handler import output_decrypt_path

from core.logger import logger

from core.exceptions import (
    InvalidPasswordError,
    CorruptedFileError,
    UnsupportedVersionError,
)


def decrypt_file(file_path: str, password: str) -> Path:
    """
    Decrypt encrypted file.
    """

    file_path = Path(file_path)

    with open(file_path, "rb") as file:

        magic = file.read(len(MAGIC))

        if magic != MAGIC:
            raise CorruptedFileError("Invalid SecureCrypt file.")

        version = int.from_bytes(file.read(1), "big")

        if version != VERSION:
            raise UnsupportedVersionError(
                "Unsupported file version."
            )

        salt = file.read(SALT_SIZE)

        ciphertext = file.read()

    key = derive_key(password, salt)

    cipher = Fernet(key)

    try:

        plaintext = cipher.decrypt(ciphertext)

    except InvalidToken:

        raise InvalidPasswordError(
            "Wrong password or corrupted file."
        )

    output = output_decrypt_path(file_path)

    with open(output, "wb") as file:

        file.write(plaintext)

    logger.info("Decrypted : %s", file_path.name)

    return output
