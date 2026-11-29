# File Encryptor

A command-line tool built with Python that encrypts any file and decrypts it back, using Fernet symmetric encryption from the `cryptography` library.

## How it works
- Generates an encryption key once and saves it in `secret.key`
- Encrypts any file into a `.encrypted` version that nobody can read without the key
- Decrypts it back to the original content

## Usage
1. Install the library: `pip install cryptography`
2. Run: `python encryptor.py`
3. Choose 1 to encrypt a file, 2 to decrypt it
