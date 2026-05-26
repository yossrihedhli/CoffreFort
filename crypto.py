from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
import os

def encrypt_file(data, key):
    """
    Encrypt data using AES-GCM with the provided key.
    Returns nonce, ciphertext, tag.
    """
    if not isinstance(key, bytes) or len(key) != 32:
        raise ValueError("Key must be 32 bytes")
    nonce = os.urandom(12)  # GCM nonce is 12 bytes
    cipher = Cipher(algorithms.AES(key), modes.GCM(nonce), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(data) + encryptor.finalize()
    tag = encryptor.tag
    return nonce, ciphertext, tag

def decrypt_file(nonce, ciphertext, tag, key):
    """
    Decrypt data using AES-GCM.
    Raises exception if authentication fails.
    """
    if not isinstance(key, bytes) or len(key) != 32:
        raise ValueError("Key must be 32 bytes")
    cipher = Cipher(algorithms.AES(key), modes.GCM(nonce, tag), backend=default_backend())
    decryptor = cipher.decryptor()
    plaintext = decryptor.update(ciphertext) + decryptor.finalize()
    return plaintext