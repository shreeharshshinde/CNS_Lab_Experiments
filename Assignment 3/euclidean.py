def gcd_euclid(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a

def extended_gcd(a: int, b: int):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r if old_r >= 0 else -old_r, old_s, old_t
def mod_inverse(a: int, m: int):
    g, x, _ = extended_gcd(a, m)
    if g != 1:
        return None  
    return x % m

if __name__ == "__main__":
    a = int(input("Enter first integer (a): "))
    b = int(input("Enter second integer (b): "))

    gcd_value = gcd_euclid(a, b)
    print(f"GCD of {a} and {b} (Euclidean Algorithm) = {gcd_value}")

    g, x, y = extended_gcd(a, b)
    print("Using Extended Euclidean Algorithm:")
    print(f"GCD = {g}, x = {x}, y = {y}")
    print(f"Verification: {a}*({x}) + {b}*({y}) = {a*x + b*y}")

    if g == 1:
        inverse = mod_inverse(a, b)
        print(f"Modular Inverse of {a} mod {b} = {inverse}")
    else:
        print("Modular Inverse does not exist since GCD != 1")
