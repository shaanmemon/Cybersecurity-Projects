from cryptography.fernet import Fernet
from key_manager import load_key


def decrypt_text(encrypted_text, key):
    cipher = Fernet(key)
    decrypted_data = cipher.decrypt(encrypted_text.encode())
    return decrypted_data.decode()


if __name__ == "__main__":
    key = load_key()

    encrypted_text = input("Enter encrypted text: ")

    decrypted = decrypt_text(encrypted_text, key)

    print("\nDecrypted:", decrypted)
