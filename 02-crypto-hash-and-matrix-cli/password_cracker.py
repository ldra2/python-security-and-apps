"""
This module generates hashes for a list of passwords 
to demonstrate the importance of password security.
"""
import hashlib

# List of 10 passwords to experiment with (easy, salted, and random)
passwords = [
    "password01", "123456", "admin", # "Easy" passwords
    "salt123password01", "salt999hello", # Passwords with "salt"
    "xJ9#mP2!qR8", "aB3$dE5*fG7", "K9lM2nO4pQ6", "Z1xV3bN5mM8", "yT7uI9oP0aS" # Random
]

print("Generating hashes for 10 passwords...\n")

for pwd in passwords:
    message = pwd.encode()
    print(f"Password: {pwd}")
    print("MD5:", hashlib.md5(message).hexdigest())
    print("SHA-256:", hashlib.sha256(message).hexdigest())
    print("SHA-512:", hashlib.sha512(message).hexdigest())
    print("-" * 20)

