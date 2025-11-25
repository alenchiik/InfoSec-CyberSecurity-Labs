from utils.key_generator import generate_and_save_keys
from utils.signing import sign_message, verify_signature

def test_signature_valid_and_invalid():
    priv, pub = generate_and_save_keys()
    msg = "Подписано: Павлова А.А".encode('utf-8')
    sig = sign_message(msg, priv)
    assert verify_signature(msg, sig, pub) == True
    assert verify_signature(msg + b"!", sig, pub) == False