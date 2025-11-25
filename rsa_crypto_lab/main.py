import os  # ← Нужен для папок

from utils.key_generator import generate_and_save_keys
from utils.encryption import encrypt_message, decrypt_message
from utils.signing import sign_message, verify_signature

if __name__ == "__main__":
    # 1. Создаём нужные папки
    os.makedirs("keys", exist_ok=True)
    os.makedirs("messages", exist_ok=True)

    # 2. ГЕНЕРАЦИЯ КЛЮЧЕЙ — ЭТО ОБЯЗАТЕЛЬНО!
    private_key, public_key = generate_and_save_keys("keys/private.pem", "keys/public.pem")

    # 3. ЗАДАНИЕ 1: Шифрование
    msg = b"Hello, this is a test message!"
    ciphertext = encrypt_message(msg, public_key)
    decrypted = decrypt_message(ciphertext, private_key)
    print("Шифрование/дешифрование:", decrypted == msg)

    # 4. ЗАДАНИЕ 2: Подпись файла
    original_text = "Подписано: Павлова А.А\nЭто конфиденциальное сообщение для демонстрации RSA."
    with open("messages/original.txt", "w", encoding="utf-8") as f:
        f.write(original_text)
    print("Создан: messages/original.txt")

    with open("messages/original.txt", "rb") as f:
        message_bytes = f.read()

    # ← private_key используется ЗДЕСЬ — он уже создан выше!
    signature = sign_message(message_bytes, private_key)

    with open("messages/signed_message.txt", "w", encoding="utf-8") as f:
        f.write(signature.hex())
    print("Создан: messages/signed_message.txt (подпись в hex)")

    print("Подпись валидна:", verify_signature(message_bytes, signature, public_key))

    # Проверка на изменение
    tampered = message_bytes.replace("Павлова".encode('utf-8'), "Иванова".encode('utf-8'))
    print("Изменённое сообщение → подпись невалидна:", not verify_signature(tampered, signature, public_key))