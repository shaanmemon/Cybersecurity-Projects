import hashlib


def calculate_file_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()


def verify_hash(file_path, expected_hash):
    actual_hash = calculate_file_hash(file_path)

    if actual_hash.lower() == expected_hash.lower():
        return True, actual_hash
    else:
        return False, actual_hash


if __name__ == "__main__":
    file_path = input("Enter file path: ")
    expected_hash = input("Enter expected SHA-256 hash: ")

    match, actual_hash = verify_hash(file_path, expected_hash)

    print("\nActual Hash:", actual_hash)

    if match:
        print("✅ Hash MATCHES - File is verified.")
    else:
        print("❌ Hash DOES NOT MATCH - File is different.")
