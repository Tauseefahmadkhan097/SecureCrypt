class SecureCryptError(Exception):
    pass


class InvalidPasswordError(SecureCryptError):
    pass


class CorruptedFileError(SecureCryptError):
    pass


class UnsupportedVersionError(SecureCryptError):
    pass
