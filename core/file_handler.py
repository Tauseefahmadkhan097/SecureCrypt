from pathlib import Path

def output_encrypt_path(path):

    path = Path(path)

    return Path("encrypted") / (path.name + ".enc")


def output_decrypt_path(path):

    path = Path(path)

    return Path("decrypted") / path.stem
