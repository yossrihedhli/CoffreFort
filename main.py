import os
import logging
from fingerprint import fingerprint_to_key
from crypto import encrypt_file, decrypt_file
from database import init_db, add_user, get_user, increment_failed_attempts, reset_failed_attempts
from watermark import watermark_data, remove_watermark

# Constants
ENCRYPTED_DIR = "encrypted"
FILES_DIR = "files"
FINGERPRINTS_DIR = "fingerprints"
LOG_FILE = "logs.txt"

# Setup logging
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def ensure_directories():
    for dir_path in [ENCRYPTED_DIR, FILES_DIR, FINGERPRINTS_DIR]:
        os.makedirs(dir_path, exist_ok=True)

def encrypt_process(user, fp_path, file_path, output_path=None):
    try:
        user_data = get_user(user)
        if not user_data:
            print("User not found")
            return

        if user_data['locked']:
            print("Account locked")
            return

        if fp_path != user_data['fingerprint_path']:
            increment_failed_attempts(user)
            print("Fingerprint mismatch")
            return

        if not os.path.isfile(file_path):
            print("File not found")
            return

        key = fingerprint_to_key(fp_path, user_data['salt'])

        with open(file_path, "rb") as f:
            data = f.read()

        watermarked_data = watermark_data(data)

        nonce, ciphertext, tag = encrypt_file(watermarked_data, key)

        if output_path is None:
            output_path = os.path.join(
                ENCRYPTED_DIR,
                os.path.basename(file_path) + ".enc"
            )

        with open(output_path, "wb") as f:
            f.write(nonce + tag + ciphertext)

        reset_failed_attempts(user)
        print("Encryption successful")

    except Exception as e:
        increment_failed_attempts(user)
        print("Encryption failed:", e)

def decrypt_process(user, fp_path, encrypted_path, output_path=None):
    try:
        user_data = get_user(user)
        if not user_data:
            print("User not found")
            return

        if user_data['locked']:
            print("Account locked")
            return

        if fp_path != user_data['fingerprint_path']:
            increment_failed_attempts(user)
            print("Fingerprint mismatch")
            return

        if not os.path.isfile(encrypted_path):
            print("Encrypted file not found")
            return

        key = fingerprint_to_key(fp_path, user_data['salt'])

        with open(encrypted_path, "rb") as f:
            content = f.read()

        nonce = content[:12]
        tag = content[12:28]
        ciphertext = content[28:]

        decrypted_data = decrypt_file(nonce, ciphertext, tag, key)
        clean_data = remove_watermark(decrypted_data)

        if output_path is None:
            base_name = os.path.basename(encrypted_path).replace(".enc", "")
            output_path = os.path.join(
                FILES_DIR,
                f"decrypted_{base_name}"
            )

        with open(output_path, "wb") as f:
            f.write(clean_data)

        reset_failed_attempts(user)
        print("Decryption successful")

    except Exception as e:
        increment_failed_attempts(user)
        print("Decryption failed:", e)

# Init
init_db()
ensure_directories()

# ===== MENU =====
if __name__ == "__main__":
    while True:
        print("\n=== CoffreFort Menu ===")
        print("1. Register User")
        print("2. Encrypt File")
        print("3. Decrypt File")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            user = input("Username: ")
            fp = input("Fingerprint path: ")
            try:
                add_user(user, fp)
                print("User added successfully")
            except Exception as e:
                print("Error:", e)

        elif choice == "2":
            user = input("Username: ")
            fp = input("Fingerprint path: ")
            file = input("File path: ")
            encrypt_process(user, fp, file)

        elif choice == "3":
            user = input("Username: ")
            fp = input("Fingerprint path: ")
            file = input("Encrypted file path: ")
            decrypt_process(user, fp, file)

        elif choice == "4":
            print("Bye 👋")
            break

        else:
            print("Invalid choice")