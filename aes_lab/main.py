import os
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

def generate_key():
    """1. Генерация криптостойкого ключа AES-256 (32 байта)"""
    key = os.urandom(32)
    print("Сгенерирован ключ AES-256 (hex):", key.hex())
    return key

def encrypt_message(message, key):
    """2. Шифрование в режиме CBC с PKCS7-дополнением"""
    iv = os.urandom(16)  # Случайный IV (16 байт)
    print("Сгенерирован IV (hex):", iv.hex())
    
    # Дополнение PKCS7
    padder = padding.PKCS7(algorithms.AES.block_size).padder()
    padded_data = padder.update(message.encode('utf-8')) + padder.finalize()
    
    # Шифрование
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(padded_data) + encryptor.finalize()
    
    print("Шифротекст (hex):", ciphertext.hex())
    return ciphertext, iv

def save_to_files(key, iv, ciphertext):
    """3. Сохранение ключа, IV и шифротекста в отдельные файлы"""
    with open('key.bin', 'wb') as f:
        f.write(key)
    with open('iv.bin', 'wb') as f:
        f.write(iv)
    with open('ciphertext.bin', 'wb') as f:
        f.write(ciphertext)
    print("Файлы сохранены: key.bin, iv.bin, ciphertext.bin")

def decrypt_message():
    """4. Дешифрование и восстановление исходного сообщения"""
    # Загрузка из файлов
    with open('key.bin', 'rb') as f:
        key = f.read()
    with open('iv.bin', 'rb') as f:
        iv = f.read()
    with open('ciphertext.bin', 'rb') as f:
        ciphertext = f.read()
    
    # Дешифрование
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    padded_data = decryptor.update(ciphertext) + decryptor.finalize()
    
    # Удаление дополнения
    unpadder = padding.PKCS7(algorithms.AES.block_size).unpadder()
    original_data = unpadder.update(padded_data) + unpadder.finalize()
    
    original_message = original_data.decode('utf-8')
    print("Расшифрованное сообщение:", original_message)
    return original_message

def analyze_resilience():
    """5. Анализ устойчивости к изменениям (повреждение шифротекста или IV)"""
    print("\n" + "="*50)
    print("АНАЛИЗ УСТОЙЧИВОСТИ К ПОВРЕЖДЕНИЯМ")
    print("="*50)
    
    # Загружаем оригиналы
    with open('key.bin', 'rb') as f:
        key = f.read()
    with open('iv.bin', 'rb') as f:
        original_iv = f.read()
    with open('ciphertext.bin', 'rb') as f:
        original_ciphertext = f.read()
    
    # Тест 1: Повреждение шифротекста
    corrupted_ct = bytearray(original_ciphertext)
    corrupted_ct[0] = (corrupted_ct[0] + 1) % 256  # Меняем первый байт
    print("\nТест 1: Повреждён шифротекст (первый байт изменён)")
    try:
        cipher = Cipher(algorithms.AES(key), modes.CBC(original_iv), backend=default_backend())
        decryptor = cipher.decryptor()
        padded_data = decryptor.update(bytes(corrupted_ct)) + decryptor.finalize()
        unpadder = padding.PKCS7(algorithms.AES.block_size).unpadder()
        unpadder.update(padded_data) + unpadder.finalize()
    except Exception as e:
        print("Ошибка дешифрования:", str(e))
        print("Вывод: В режиме CBC повреждение одного блока шифротекста")
        print("      → влияет на текущий и следующий блок при дешифровании.")
        print("      → приводит к искажению данных и ошибке дополнения.")
    
    # Тест 2: Повреждение IV
    corrupted_iv = bytearray(original_iv)
    corrupted_iv[0] = (corrupted_iv[0] + 1) % 256
    print("\nТест 2: Повреждён IV (первый байт изменён)")
    try:
        cipher = Cipher(algorithms.AES(key), modes.CBC(bytes(corrupted_iv)), backend=default_backend())
        decryptor = cipher.decryptor()
        padded_data = decryptor.update(original_ciphertext) + decryptor.finalize()
        unpadder = padding.PKCS7(algorithms.AES.block_size).unpadder()
        data = unpadder.update(padded_data) + unpadder.finalize()
        print("Частичное восстановление:", data.decode('utf-8', errors='ignore'))
        print("Вывод: Изменение IV влияет ТОЛЬКО на первый блок сообщения.")
        print("      Остальные блоки расшифровываются корректно (если нет ошибок дополнения).")
    except Exception as e:
        print("Ошибка при дешифровании:", str(e))

if __name__ == "__main__":
    print("ПРАКТИЧЕСКАЯ РАБОТА: AES-256 в режиме CBC")
    print("-" * 50)
    message = input("Введите сообщение для шифрования: ")
    
    # 1-3: Генерация, шифрование, сохранение
    key = generate_key()
    ciphertext, iv = encrypt_message(message, key)
    save_to_files(key, iv, ciphertext)
    
    # 4: Дешифрование
    print("\n" + "-"*50)
    print("ДЕШИФРОВАНИЕ")
    print("-"*50)
    decrypt_message()
    
    # 5: Анализ
    analyze_resilience()