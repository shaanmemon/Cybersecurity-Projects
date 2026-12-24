from cryptography.fernet import Fernet


def generate_key():
    key = Fernet.generate_key()

    with open("secret.key", "wb") as file:
        file.write(key)

    print("✅ New encryption key generated and saved.")


def load_key():
    with open("secret.key", "rb") as file:
        return file.read()


if __name__ == "__main__":
    generate_key()

    key = load_key()

    print("Key loaded successfully.")
