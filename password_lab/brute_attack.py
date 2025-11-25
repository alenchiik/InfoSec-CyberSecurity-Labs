import json
import gostcrypto  # Импорт новой библиотеки
from itertools import product
import time

def hash_password(password: str) -> str:
    """ГОСТ Р 34.11-2012 (Стрейбог-256) — российский стандарт"""
    hasher = gostcrypto.gosthash.new('streebog256', data=password.encode('utf-8'))
    return hasher.hexdigest()

alphabet = 'abcdefghijklmnopqrstuvwxyz0123456789'  # 36 символов

def brute(login, max_len=6):
    try:
        users = json.load(open('users.json', encoding='utf-8'))
    except FileNotFoundError:
        print("users.json не найден")
        return
    if login not in users:
        print("Пользователь не найден")
        return
    target = users[login]
    print(f"Атака на {login}... (хеш: {target[:16]}...)")
    start = time.time()
    attempts = 0
    for length in range(1, max_len + 1):
        for combo in product(alphabet, repeat=length):
            attempts += 1
            pwd = ''.join(combo)
            if hash_password(pwd) == target:
                print(f"\nПАРОЛЬ ВЗЛОМАН: {pwd}")
                print(f"Попыток: {attempts:,} | Время: {time.time()-start:.2f} сек")
                return
    print("Пароль не найден :(")

if __name__ == "__main__":
    login = input("Логин для взлома: ")
    brute(login)