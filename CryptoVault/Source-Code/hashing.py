import hashlib


def generate_hash(text, algorithm):
    data = text.encode()

    if algorithm == "md5":
        return hashlib.md5(data).hexdigest()

    elif algorithm == "sha1":
        return hashlib.sha1(data).hexdigest()

    elif algorithm == "sha256":
        return hashlib.sha256(data).hexdigest()

    elif algorithm == "sha512":
        return hashlib.sha512(data).hexdigest()

    elif algorithm == "sha3_256":
        return hashlib.sha3_256(data).hexdigest()

    elif algorithm == "blake2b":
        return hashlib.blake2b(data).hexdigest()

    else:
        return "Invalid algorithm"


if __name__ == "__main__":
    text = input("Enter text to hash: ")

    print("\nMD5:       ", generate_hash(text, "md5"))
    print("SHA-1:     ", generate_hash(text, "sha1"))
    print("SHA-256:   ", generate_hash(text, "sha256"))
    print("SHA-512:   ", generate_hash(text, "sha512"))
    print("SHA3-256:  ", generate_hash(text, "sha3_256"))
    print("BLAKE2b:   ", generate_hash(text, "blake2b"))
