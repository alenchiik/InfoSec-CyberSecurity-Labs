from utils.key_generator import generate_and_save_keys
from utils.encryption import encrypt_message, decrypt_message

def test_encryption_decryption():
    priv, pub = generate_and_save_keys()
    msg = b"Test 123"
    assert decrypt_message(encrypt_message(msg, pub), priv) == msg