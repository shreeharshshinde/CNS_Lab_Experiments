import random
from sympy import isprime, mod_inverse

# Function to generate large prime
def generate_prime(start=100, end=300):
    while True:
        num = random.randint(start, end)
        if isprime(num):
            return num

# Step 1: Key Generation
p = generate_prime()
q = generate_prime()
n = p * q
phi = (p - 1) * (q - 1)

# Step 2: Choose e
e = 65537
if phi % e == 0:  # if not coprime, choose another
    e = 17

# Step 3: Calculate d
d = mod_inverse(e, phi)

print("Public Key: (", e, ",", n, ")")
print("Private Key: (", d, ",", n, ")")

# Step 4: Encryption
M = int(input("Enter a number: "))  # plaintext (numeric)
C = pow(M, e, n)
print("Encrypted Message:", C)

# Step 5: Decryption
decrypted = pow(C, d, n)
print("Decrypted Message:", decrypted)
