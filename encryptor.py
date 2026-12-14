import sys
from cryptography.fernet import Fernet

def load_key():
    return open("secret.key", "rb").read()

def main():
    cmd, *args = sys.argv[1:]
    if cmd == "genkey":
        key = Fernet.generate_key()
        open("secret.key", "wb").write(key)
    elif cmd == "encrypt":
        data = open(args[0], "rb").read()
        token = Fernet(load_key()).encrypt(data)
        open(args[0] + ".enc", "wb").write(token)
    elif cmd == "decrypt":
        data = open(args[0], "rb").read()
        plain = Fernet(load_key()).decrypt(data)
        open(args[0][:-4], "wb").write(plain)

main()
