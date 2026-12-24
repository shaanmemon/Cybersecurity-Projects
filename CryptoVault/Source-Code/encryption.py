from cryptography.fernet import Fernet
from key_manager import load_key


def encrypt_text(text, key):
    cipher = Fernet(key)
    encrypted_data = cipher.encrypt(text.encode())
    return encrypted_data


if __name__ == "__main__":
    key = load_key()

    text = input("Enter text to encrypt: ")

    encrypted = encrypt_text(text, key)

    print("\nEncrypted:", encrypted.decode())
