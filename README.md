# SecureFile – File Encryption and Decryption Tool

A Python Flask-based web application for secure file encryption and decryption using **AES-256-GCM authenticated encryption**.

## Project Overview

SecureFile helps users protect files using password-based encryption. It uses PBKDF2-HMAC-SHA256 to derive a cryptographic key from the user's password and AES-256-GCM to provide confidentiality and integrity.

## Features

- AES-256-GCM authenticated file encryption.
- Password-based key derivation using PBKDF2-HMAC-SHA256.
- Random 16-byte salt and 12-byte nonce for each encryption operation.
- File integrity and authentication verification.
- Incorrect password and tampered-file detection.
- Empty-file validation.
- Flask-based web interface.
- File upload limit of 20 MB.
- In-memory file processing.

## Technology Stack

- Python 3.14.6
- Flask 3.1.3
- Cryptography 51.0.1
- HTML5 and CSS3

## Project Structure

```text
SecureFile-File-Encryption-Tool/
├── app.py
├── crypto_utils.py
├── test_crypto.py
├── tamper_file.py
├── templates/
│   └── index.html
├── static/
│   └── css/
│       └── style.css
├── Project-Report/
├── README.md
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/SecureFile-File-Encryption-Tool.git
cd SecureFile-File-Encryption-Tool
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install Flask==3.1.3 cryptography==51.0.1
```

4. Set the Flask secret key in PowerShell:

```powershell
$env:FLASK_SECRET_KEY = python -c "import secrets; print(secrets.token_hex(32))"
```

5. Start the application:

```bash
python app.py
```

6. Open your browser:

```text
http://127.0.0.1:5000
```

## Testing

Run the automated tests:

```bash
python test_crypto.py
```

The following test cases passed:

- Encryption and decryption round-trip.
- Incorrect password rejection.
- Tampered encrypted file detection.

## Security Implementation

- AES-256-GCM authenticated encryption.
- PBKDF2-HMAC-SHA256 with 600,000 iterations.
- Random salt and nonce generation.
- Authentication verification during decryption.
- Passwords and secret keys are not stored in the repository.

## Project Report

The detailed project report is available in the `Project-Report` folder.

## Author

**Abhishek Singh**

Cybersecurity Student | Python | Flask | Cryptography

---

*Developed as part of the Labmentix Cybersecurity Training Program.*
