import hashlib

def sha1_hash(text):
    hash_object = hashlib.sha1(text.encode())
    return hash_object.hexdigest()

def main():
    print("=== SHA-1 Message Digest Calculation ===")
    
    message = input("Enter text message: ")
    
    digest = sha1_hash(message)
    
    print("\nOriginal Message:", message)
    print("SHA-1 Digest (Hexadecimal):", digest)
    
    choice = input("\nWould you like to test avalanche effect (y/n)? ").lower()
    if choice == 'y':
        modified_message = input("Enter modified text message: ")
        modified_digest = sha1_hash(modified_message)
        
        print("\nModified Message:", modified_message)
        print("New SHA-1 Digest:", modified_digest)
        
        print("\n Avalanche Effect Demonstration:")
        print("Original Digest :", digest)
        print("Modified Digest :", modified_digest)
        print("Even a small change in message drastically changes the hash value.")

if __name__ == "__main__":
    main()
