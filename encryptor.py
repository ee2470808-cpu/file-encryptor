from cryptography.fernet import Fernet
import os

KEY_FILE = "secret.key"

def load_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
        print("New key created and saved in secret.key")
    with open(KEY_FILE, "rb") as f:
        return f.read()

def encrypt_file(path):
    fernet = Fernet(load_key())
    with open(path, "rb") as f:
        data = f.read()
    encrypted = fernet.encrypt(data)
    with open(path + ".encrypted", "wb") as f:
        f.write(encrypted)
    print("Encrypted -> " + path + ".encrypted")

def decrypt_file(path):
    fernet = Fernet(load_key())
    with open(path, "rb") as f:
        data = f.read()
    decrypted = fernet.decrypt(data)
    out = path.replace(".encrypted", "") + ".decrypted"
    with open(out, "wb") as f:
        f.write(decrypted)
    print("Decrypted -> " + out)

while True:
    print("\n1) Encrypt a file")
    print("2) Decrypt a file")
    print("3) Exit")
    choice = input("Choose: ").strip()
    if choice == "1":
        encrypt_file(input("File path: ").strip().strip('"'))
    elif choice == "2":
        decrypt_file(input("File path: ").strip().strip('"'))
    elif choice == "3":
        break