# CoffreFort

CoffreFort is a secure file encryption and decryption system that uses fingerprint authentication for access control. It combines AES encryption with biometric verification to ensure that only authorized users can encrypt and decrypt files.

## Features

- **Fingerprint Authentication**: Uses fingerprint images to generate encryption keys
- **AES Encryption**: Secure AES-EAX mode encryption for file protection
- **User Management**: SQLite database for storing user information
- **Logging**: Comprehensive logging of all operations
- **Watermarking**: Basic text watermarking functionality (extensible)

## Project Structure

```
CoffreFort/
│
├── main.py              # Main application entry point with encryption/decryption processes
├── crypto.py            # AES encryption and decryption functions
├── fingerprint.py       # Fingerprint image processing and key generation
├── database.py          # SQLite database operations for user management
├── watermark.py         # Text watermarking utilities
├── logs.txt             # Operation logs
├── users.db             # SQLite database file
├── fingerprints/        # Directory for storing fingerprint images
├── files/               # Directory for original files
└── encrypted/           # Directory for encrypted files
```

## Installation

1. Install Python dependencies:
   ```bash
   pip install opencv-python pycryptodome
   ```

2. Ensure you have fingerprint images in the `fingerprints/` directory

## Usage

### Adding a User
```python
from database import add_user
add_user("username", "fingerprints/fingerprint_image.png")
```

### Encrypting a File
```python
from main import encrypt_process
encrypt_process("username", "fingerprints/fingerprint_image.png", "files/file_to_encrypt.txt")
```

### Decrypting a File
```python
from main import decrypt_process
decrypt_process("username", "fingerprints/fingerprint_image.png")
```

## Security Notes

- Fingerprint images are used to generate unique encryption keys
- AES-EAX provides authenticated encryption
- All operations are logged for audit purposes
- Files are stored in dedicated directories for organization

## Future Enhancements

- GUI interface
- Multiple file support
- Advanced watermarking
- Biometric sensor integration
- Cloud storage integration</content>
<parameter name="filePath">c:\Users\yossr\Desktop\CoffreFort\README.md