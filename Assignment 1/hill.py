import numpy as np

def mod_inverse(a, m):
    a = a % m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

def hill_encrypt(plaintext, key_matrix):
    n = key_matrix.shape[0]
    plaintext = plaintext.upper().replace(" ", "")
    while len(plaintext) % n != 0:
        plaintext += 'X'

    ciphertext = ""
    for i in range(0, len(plaintext), n):
        block = plaintext[i:i+n]
        vector = [ord(c) - 65 for c in block]
        encrypted_vector = np.dot(key_matrix, vector) % 26
        ciphertext += "".join(chr(num + 65) for num in encrypted_vector)
    return ciphertext

def hill_decrypt(ciphertext, key_matrix):
    n = key_matrix.shape[0]
    det = int(round(np.linalg.det(key_matrix))) % 26
    det_inv = mod_inverse(det, 26)
    if det_inv is None:
        raise ValueError("Key matrix is not invertible modulo 26")

    adjugate = np.round(det * np.linalg.inv(key_matrix)).astype(int) % 26
    inv_key = (det_inv * adjugate) % 26

    plaintext = ""
    for i in range(0, len(ciphertext), n):
        block = ciphertext[i:i+n]
        vector = [ord(c) - 65 for c in block]
        decrypted_vector = np.dot(inv_key, vector) % 26
        plaintext += "".join(chr(num + 65) for num in decrypted_vector)
    return plaintext

key_matrix = np.array([[3, 3], [2, 5]])
text = "HI"
encrypted = hill_encrypt(text, key_matrix)
decrypted = hill_decrypt(encrypted, key_matrix)

print("Hill Cipher Example")
print("Plaintext:", text)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
