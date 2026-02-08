import re

def caesar_encrypt(text, key):
    result = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + key) % 26 + start)
        else:
            result += char
    return result

def caesar_decrypt(text, key):
    return caesar_encrypt(text, -key)

def railfence_encrypt(text, rails):
    if rails == 1:
        return text
    
    fence = [[] for _ in range(rails)]
    rail = 0
    direction = 1
    
    for char in text:
        fence[rail].append(char)
        rail += direction
        if rail == rails - 1 or rail == 0:
            direction *= -1
            
    return "".join(["".join(r) for r in fence])

def railfence_decrypt(cipher, rails):
    if rails == 1:
        return cipher
    
    length = len(cipher)
    fence = [['\n' for _ in range(length)] for _ in range(rails)]
    
    rail = 0
    direction = 1
    for i in range(length):
        fence[rail][i] = '*'
        rail += direction
        if rail == rails - 1 or rail == 0:
            direction *= -1
            
    index = 0
    for r in range(rails):
        for c in range(length):
            if fence[r][c] == '*' and index < length:
                fence[r][c] = cipher[index]
                index += 1
                
    result = []
    rail = 0
    direction = 1
    for i in range(length):
        result.append(fence[rail][i])
        rail += direction
        if rail == rails - 1 or rail == 0:
            direction *= -1
            
    return "".join(result)

def playfair_prepare_key(key):
    key = key.upper().replace('J', 'I')
    key = re.sub(r'[^A-Z]', '', key)
    
    matrix = []
    seen = set()
    for char in key:
        if char not in seen:
            matrix.append(char)
            seen.add(char)
            
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    for char in alphabet:
        if char not in seen:
            matrix.append(char)
            seen.add(char)
            
    return [matrix[i:i+5] for i in range(0, 25, 5)]

def playfair_find_position(matrix, char):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == char:
                return r, c
    return None

def playfair_encrypt(text, key):
    matrix = playfair_prepare_key(key)
    text = text.upper().replace('J', 'I')
    text = re.sub(r'[^A-Z]', '', text)
    
    prepared_text = ""
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else 'X'
        
        if a == b:
            prepared_text += a + 'X'
            i += 1
        else:
            prepared_text += a + b
            i += 2
            
    if len(prepared_text) % 2 != 0:
        prepared_text += 'X'
        
    result = ""
    for i in range(0, len(prepared_text), 2):
        a = prepared_text[i]
        b = prepared_text[i+1]
        
        r1, c1 = playfair_find_position(matrix, a)
        r2, c2 = playfair_find_position(matrix, b)
        
        if r1 == r2:
            result += matrix[r1][(c1 + 1) % 5]
            result += matrix[r2][(c2 + 1) % 5]
        elif c1 == c2:
            result += matrix[(r1 + 1) % 5][c1]
            result += matrix[(r2 + 1) % 5][c2]
        else:
            result += matrix[r1][c2]
            result += matrix[r2][c1]
            
    return result

def playfair_decrypt(cipher, key):
    matrix = playfair_prepare_key(key)
    result = ""
    for i in range(0, len(cipher), 2):
        a = cipher[i]
        b = cipher[i+1]
        
        r1, c1 = playfair_find_position(matrix, a)
        r2, c2 = playfair_find_position(matrix, b)
        
        if r1 == r2:
            result += matrix[r1][(c1 - 1) % 5]
            result += matrix[r2][(c2 - 1) % 5]
        elif c1 == c2:
            result += matrix[(r1 - 1) % 5][c1]
            result += matrix[(r2 - 1) % 5][c2]
        else:
            result += matrix[r1][c2]
            result += matrix[r2][c1]
            
    return result

def encrypt_combined(text, caesar_key, rail_key, playfair_key):
    # Caesar -> Railfence -> Playfair
    step1 = caesar_encrypt(text, caesar_key)
    step2 = railfence_encrypt(step1, rail_key)
    step3 = playfair_encrypt(step2, playfair_key)
    return step3

def decrypt_combined(text, caesar_key, rail_key, playfair_key):
    # Playfair -> Railfence -> Caesar (Reverse order)
    step1 = playfair_decrypt(text, playfair_key)
    step2 = railfence_decrypt(step1, rail_key)
    step3 = caesar_decrypt(step2, caesar_key)
    return step3
