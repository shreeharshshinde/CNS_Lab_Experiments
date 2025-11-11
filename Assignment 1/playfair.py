import numpy as np

def playfair_prepare_text(text):
    text = text.upper().replace('J', 'I')
    prepared = ""
    i = 0
    while i < len(text):
        char1 = text[i]
        if i + 1 < len(text):
            char2 = text[i+1]
            if char1 == char2:
                prepared += char1 + 'X'
                i += 1
            else:
                prepared += char1 + char2
                i += 2
        else:
            prepared += char1 + 'X'
            i += 1
    return prepared

def playfair_generate_key_matrix(key):
    key = key.upper().replace('J', 'I')
    matrix = []
    used = set()
    for char in key:
        if char not in used and char.isalpha():
            matrix.append(char)
            used.add(char)
    for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if char not in used:
            matrix.append(char)
            used.add(char)
    return np.array(matrix).reshape(5,5)

def playfair_find_pos(matrix, char):
    pos = np.where(matrix == char)
    return pos[0][0], pos[1][0]

def playfair_encrypt(plaintext, key):
    matrix = playfair_generate_key_matrix(key)
    prepared_text = playfair_prepare_text(plaintext)
    ciphertext = ""
    for i in range(0, len(prepared_text), 2):
        a, b = prepared_text[i], prepared_text[i+1]
        r1, c1 = playfair_find_pos(matrix, a)
        r2, c2 = playfair_find_pos(matrix, b)
        if r1 == r2:
            ciphertext += matrix[r1, (c1+1) % 5] + matrix[r2, (c2+1) % 5]
        elif c1 == c2:
            ciphertext += matrix[(r1+1) % 5, c1] + matrix[(r2+1) % 5, c2]
        else:
            ciphertext += matrix[r1, c2] + matrix[r2, c1]
    return ciphertext

def playfair_decrypt(ciphertext, key):
    matrix = playfair_generate_key_matrix(key)
    plaintext = ""
    for i in range(0, len(ciphertext), 2):
        a, b = ciphertext[i], ciphertext[i+1]
        r1, c1 = playfair_find_pos(matrix, a)
        r2, c2 = playfair_find_pos(matrix, b)
        if r1 == r2:
            plaintext += matrix[r1, (c1-1) % 5] + matrix[r2, (c2-1) % 5]
        elif c1 == c2:
            plaintext += matrix[(r1-1) % 5, c1] + matrix[(r2-1) % 5, c2]
        else:
            plaintext += matrix[r1, c2] + matrix[r2, c1]
    return plaintext

text = input("Enter text to encrypt: ")
key = input("Enter key: ")

encrypted = playfair_encrypt(text, key)
decrypted = playfair_decrypt(encrypted, key)

print("Plaintext:", text)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
