import json
import gostcrypto

def hash_password(password: str) -> str:
    """ГОСТ Р 34.11-2012 (Стрейбог-256) — российский стандарт"""
    hasher = gostcrypto.gosthash.new('streebog256', data=password.encode('utf-8'))
    return hasher.hexdigest()

def load_users():
    try:
        with open('users.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_users(users):
    with open('users.json', 'w', encoding='utf-8') as f:
        json.dump(users, f, indent=4, ensure_ascii=False)

def register():
    login = input("Введите логин: ").strip()
    if not login:
        print("Ошибка: логин пустой")
        return
    password = input("Введите пароль: ").strip()
    if not password:
        print("Ошибка: пароль пустой")
        return
    
    users = load_users()
    if login in users:
        print("Ошибка: такой логин уже существует")
        return
    
    users[login] = hash_password(password)
    save_users(users)
    print("Регистрация успешна!")

def authorize():
    login = input("Введите логин: ").strip()
    password = input("Введите пароль: ").strip()
    
    users = load_users()
    if login in users and users[login] == hash_password(password):
        print("АВТОРИЗАЦИЯ УСПЕШНА!")
    else:
        print("Неверный логин или пароль")

def main():
    print("Система аутентификации (ГОСТ Р 34.11-2012)")

    while True:
        print("\n1. Регистрация\n2. Вход\n3. Выход")
        c = input("→ ").strip()
        if c == '1':
            register()
        elif c == '2':
            authorize()
        elif c == '3':
            print("До свидания!")
            break
        else:
            print("Неверный выбор")

if __name__ == "__main__":
    main()