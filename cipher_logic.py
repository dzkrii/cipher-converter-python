import re

# --- CAESAR ---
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

# --- RAIL FENCE ---
def railfence_encrypt(text, rails):
    if rails <= 1: return text
    fence = [[] for _ in range(rails)]
    rail = 0
    direction = 1
    for char in text:
        fence[rail].append(char)
        rail += direction
        if rail == rails - 1 or rail == 0: direction *= -1
    return "".join(["".join(r) for r in fence])

def railfence_decrypt(cipher, rails):
    if rails <= 1: return cipher
    length = len(cipher)
    fence = [['\n' for _ in range(length)] for _ in range(rails)]
    rail = 0
    direction = 1
    for i in range(length):
        fence[rail][i] = '*'
        rail += direction
        if rail == rails - 1 or rail == 0: direction *= -1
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
        if rail == rails - 1 or rail == 0: direction *= -1
    return "".join(result)

# --- AFFINE ---
# E(x) = (a*x + b) mod 26
def affine_encrypt(text, a, b):
    result = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            x = ord(char) - start
            result += chr(((a * x + b) % 26) + start)
        else:
            result += char
    return result

# D(x) = a_inv * (x - b) mod 26
def affine_decrypt(text, a, b):
    # Cari modular multiplicative inverse dari a mod 26
    a_inv = 0
    for i in range(1, 26):
        if (a * i) % 26 == 1:
            a_inv = i
            break
    if a_inv == 0: return text # Return original if a is not coprime to 26

    result = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            x = ord(char) - start
            result += chr(((a_inv * (x - b)) % 26) + start)
        else:
            result += char
    return result

# --- ORCHESTRATOR ---
def encrypt_combined(text, caesar_key, rail_key, affine_a, affine_b):
    # Step 1: Caesar
    res = caesar_encrypt(text, caesar_key)
    # Step 2: Rail Fence
    res = railfence_encrypt(res, rail_key)
    # Step 3: Affine
    res = affine_encrypt(res, affine_a, affine_b)
    return res

def decrypt_combined(text, caesar_key, rail_key, affine_a, affine_b):
    # Reverse: Affine -> Rail Fence -> Caesar
    res = affine_decrypt(text, affine_a, affine_b)
    res = railfence_decrypt(res, rail_key)
    res = caesar_decrypt(res, caesar_key)
    return res
