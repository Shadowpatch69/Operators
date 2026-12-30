def shift_text(text, shift):
    result = ""

    for char in text:
        if char.isupper():
            # Letters A-Z are numbers 65-90 in ASCII
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        elif char.islower():
            # Letters a-z are numbers 97-122 in ASCII
            result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            # Keep spaces, numbers and symbols unchanged
            result += char

    return result


def encrypt(text, key):
    return shift_text(text, key)


def decrypt(text, key):
    return shift_text(text, -key)


def brute_force(ciphertext):
    print("\nTrying all 25 possible keys:")
    for key in range(1, 26):
        print(f"Key {key:2}: {decrypt(ciphertext, key)}")


# ---------- Main menu ----------
while True:
    print("\n=== Caesar Cipher Tool ===")
    print("1. Encrypt a message")
    print("2. Decrypt a message")
    print("3. Break a cipher (brute force)")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        message = input("Enter the message: ")
        key = int(input("Enter the key (1-25): "))
        print("Encrypted message:", encrypt(message, key))

    elif choice == "2":
        message = input("Enter the encrypted message: ")
        key = int(input("Enter the key (1-25): "))
        print("Decrypted message:", decrypt(message, key))

    elif choice == "3":
        message = input("Enter the encrypted message: ")
        brute_force(message)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please enter 1, 2, 3 or 4.")