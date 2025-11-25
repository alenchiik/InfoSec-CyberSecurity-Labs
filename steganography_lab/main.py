import os

def text_to_bits(text):
    return ''.join(format(byte, '08b') for byte in text.encode('utf-8'))

def bits_to_text(bits):
    bits = bits[:len(bits) - (len(bits) % 8)] if len(bits) % 8 else bits
    bytes_list = [int(bits[i:i+8], 2) for i in range(0, len(bits), 8)]
    return bytes(bytes_list).decode('utf-8')

# ==================== ЗАДАНИЕ 1 ====================
def encode_task1(container_path, hidden_path, output_path):
    with open(container_path, 'r', encoding='utf-8') as f:
        lines = [line.rstrip('\n') + '\n' for line in f.readlines()]
    
    with open(hidden_path, 'r', encoding='utf-8') as f:
        hidden = f.read().strip()
    
    bits = text_to_bits(hidden)
    
    while len(lines) < len(bits):
        lines.append('\n')
    
    result = []
    for i, line in enumerate(lines):
        clean = line.rstrip('\n')
        if i < len(bits) and bits[i] == '1':
            result.append(clean + ' \n')
        else:
            result.append(clean + '\n')
    
    with open(output_path, 'w', encoding='utf-8', newline='\n') as f:
        f.writelines(result)

def decode_task1(encoded_path, output_path):
    with open(encoded_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    bits = ''
    for line in lines:
        if line.endswith(' \n'):
            bits += '1'
        else:
            bits += '0'
    
    decoded = bits_to_text(bits)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(decoded)

# ==================== ЗАДАНИЕ 2 ====================
ANALOGS = {
    'А': 'A', 'а': 'a',
    'В': 'B', 'в': 'b',
    'Е': 'E', 'е': 'e',
    'К': 'K', 'к': 'k',
    'М': 'M', 'м': 'm',
    'Н': 'H', 'н': 'h',
    'О': 'O', 'о': 'o',
    'Р': 'P', 'п': 'p',  
    'С': 'C', 'с': 'c',
    'Т': 'T', 'т': 't',
    'У': 'Y', 'у': 'y',
    'Х': 'X', 'х': 'x',
    'Р': 'P', 'р': 'p', 
}

def encode_task2(container_path, hidden_path, output_path):
    with open(container_path, 'r', encoding='utf-8') as f:
        text = f.read()
    
    with open(hidden_path, 'r', encoding='utf-8') as f:
        hidden = f.read().strip()
    
    bits = text_to_bits(hidden)
    chars = list(text)
    
    positions = [i for i, c in enumerate(chars) if c in ANALOGS]
    
    if not positions:
        print("ОШИБКА: в контейнере нет ни одной буквы-аналога!")
        return
    
    for i in range(len(bits)):
        pos = positions[i % len(positions)]
        if bits[i] == '1':
            chars[pos] = ANALOGS[chars[pos]]
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(''.join(chars))

def decode_task2(encoded_path, output_path):
    with open(encoded_path, 'r', encoding='utf-8') as f:
        text = f.read()
    
    bits = ''
    eng_letters = set(ANALOGS.values())
    
    for c in text:
        if c in ANALOGS:       
            bits += '0'
        elif c in eng_letters: 
            bits += '1'
    
    decoded = bits_to_text(bits)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(decoded)

if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    
    print("Задание 1...")
    encode_task1("inputs/container_task1.txt", "inputs/hidden_task1.txt", "outputs/encoded_task1.txt")
    decode_task1("outputs/encoded_task1.txt", "outputs/decoded_task1.txt")
    
    print("Задание 2...")
    encode_task2("inputs/container_task2.txt", "inputs/hidden_task2.txt", "outputs/encoded_task2.txt")
    decode_task2("outputs/encoded_task2.txt", "outputs/decoded_task2.txt")
    
    print("\n Супер! Все работает)")
    print("+decoded_task1.txt")
    print("+decoded_task2.txt")