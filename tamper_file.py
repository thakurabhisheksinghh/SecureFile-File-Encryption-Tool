
from pathlib import Path
import shutil

# Ask for the original encrypted file location
file_path = Path(input("Enter full path of sample.txt.enc: ").strip().strip('"'))

if not file_path.is_file():
    raise FileNotFoundError("Encrypted file not found.")

# Read encrypted bytes
data = bytearray(file_path.read_bytes())

if len(data) <= 0:
    raise ValueError("Encrypted file is empty.")

# Modify the last byte
data[-1] ^= 1

# Save a separate tampered copy
tampered_path = file_path.with_name("sample_tampered.enc")
tampered_path.write_bytes(data)

print("\nTampered file created successfully!")
print("Location:", tampered_path)
print("Original file remains unchanged.")
