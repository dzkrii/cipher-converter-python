from cipher_logic import encrypt_combined, decrypt_combined

def test_combined():
    plaintext = "HALO"
    caesar_key = 3
    rail_key = 2
    playfair_key = "KUNCI"
    
    print(f"Original: {plaintext}")
    
    # Encrypt
    encrypted = encrypt_combined(plaintext, caesar_key, rail_key, playfair_key)
    print(f"Encrypted: {encrypted}")
    
    # Decrypt
    decrypted = decrypt_combined(encrypted, caesar_key, rail_key, playfair_key)
    print(f"Decrypted: {decrypted}")
    
    # For Playfair, the decrypted text might have extra 'X' or be uppercase/missing spaces
    # In my implementation, it will be uppercase and 'J' replaced by 'I'
    # 'HALO' -> Caesar (3) -> 'KDO R' (wait, Caesar handles spaces)
    # Let's see what happens.
    
    expected = plaintext.upper().replace('J', 'I')
    if expected in decrypted:
        print("Success: Decrypted text contains original plaintext (normalized).")
    else:
        print("Failure: Decrypted text does not match.")

if __name__ == "__main__":
    test_combined()
