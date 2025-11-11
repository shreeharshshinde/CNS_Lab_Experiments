# Diffie–Hellman Key Exchange Algorithm Implementation
# Cryptography and Network Security Lab - Walchand College of Engineering

def modexp(base, exp, mod):
    """Fast modular exponentiation: (base^exp) % mod"""
    result = 1
    base %= mod
    while exp > 0:
        if exp & 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp >>= 1
    return result

def brute_force_discrete_log(g, target, p):
    """Brute force discrete log for small p (Eve's attack demo)"""
    value = 1
    for x in range(p):
        if value == target:
            return x
        value = (value * g) % p
    return -1

def main():
    print("=== Diffie-Hellman Key Exchange ===")
    p = int(input("Enter a prime number (p): "))
    g = int(input("Enter a primitive root modulo p (g): "))
    
    a = int(input("Enter Alice's private key (a): "))
    b = int(input("Enter Bob's private key (b): "))

    # Public keys
    A = modexp(g, a, p)
    B = modexp(g, b, p)

    print(f"\nPublic values:")
    print(f"Alice's public key (A = g^a mod p): {A}")
    print(f"Bob's public key   (B = g^b mod p): {B}")

    # Shared secret keys
    K_Alice = modexp(B, a, p)
    K_Bob = modexp(A, b, p)

    print(f"\nShared secret computed by Alice: {K_Alice}")
    print(f"Shared secret computed by Bob:   {K_Bob}")

    if K_Alice == K_Bob:
        print(f"\n Shared key match confirmed: K = {K_Alice}")
    else:
        print("\n Shared keys do not match!")

    # Optional Eve attack simulation
    choice = input("\nSimulate Eve attempting to find private key? (y/n): ").lower()
    if choice == 'y':
        if p > 100000:
            print("p too large, brute force impractical.")
        else:
            print("\nEve attempting to compute Alice's private key...")
            a_found = brute_force_discrete_log(g, A, p)
            if a_found == -1:
                print("Eve failed to find Alice's private key.")
            else:
                print(f"Eve found a = {a_found}")
                K_Eve = modexp(B, a_found, p)
                print(f"Eve computed shared key: {K_Eve}")
                if K_Eve == K_Alice:
                    print("⚠️  Eve successfully derived the shared key (insecure small p).")

if __name__ == "__main__":
    main()
