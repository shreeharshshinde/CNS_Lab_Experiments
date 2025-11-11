def vigenere_encrypt(plaintext, key):
    ciphertext = ""
    plaintext = plaintext.upper()
    key = key.upper()
    key_length = len(key)
    
    for i, char in enumerate(plaintext):
        if char.isalpha():
            offset = 65
            key_val = ord(key[i % key_length]) - 65
            ciphertext += chr((ord(char) - offset + key_val) % 26 + offset)
        else:
            ciphertext += char
    return ciphertext

def vigenere_decrypt(ciphertext, key):
    plaintext = ""
    ciphertext = ciphertext.upper()
    key = key.upper()
    key_length = len(key)
    
    for i, char in enumerate(ciphertext):
        if char.isalpha():
            offset = 65
            key_val = ord(key[i % key_length]) - 65
            plaintext += chr((ord(char) - offset - key_val) % 26 + offset)
        else:
            plaintext += char
    return plaintext

text = "HELLO"
key = "KEY"
encrypted = vigenere_encrypt(text, key)
decrypted = vigenere_decrypt(encrypted, key)

print("Vigenere Cipher Example")
print("Plaintext:", text)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
