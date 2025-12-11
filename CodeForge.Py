import argparse
from rich import print
import time
from Crypto.Cipher import AES
from Crypto.Hash import SHA256
from Crypto.Protocol.KDF import PBKDF2
import base64, os

parser = argparse.ArgumentParser(description="CodeForge")

parser.add_argument("-MTB", "--MessageToBin", action="store_true",
                    help="Func Num/Text To Bin Code like 10010001")

parser.add_argument("-BTM","--BinToMessage",action="store_true",
                    help="Func Bin code To Num/Text")

parser.add_argument("-MTH","--MessageToHex",action="store_true",
                    help="Func Num/Text To Hex Code like 0x142")

parser.add_argument("-HTM","--HexToMessage", action="store_true",
                    help="Func Hex code To Num/Text")

parser.add_argument("-S","--Show", action="store_true",
                    help="Showing answer nicely")

parser.add_argument("-EC","--EnCrypt", action="store_true",
                    help="Enable EnCrypt")

parser.add_argument("-DC","--DeCrypt", action="store_true",
                    help="Enable DeCrypt")

parser.add_argument("-ECF","--EnCryptFile", action="store_true",
                    help="Enable EnCryptFile")

parser.add_argument("-DCF","--DeCryptFile", action="store_true",
                    help="Enable DeCryptFile")


args = parser.parse_args()

Funcs = {
    "MessageToBin" : args.MessageToBin,
    "BinToMessage" : args.BinToMessage,
    "MessageToHex" : args.MessageToHex,
    "HexToMessage" : args.HexToMessage,
    "Show"         : args.Show,
    "EnCrypt"      : args.EnCrypt,
    "DeCrypt"      : args.DeCrypt,
    "EnCryptFile"  : args.EnCryptFile,
    "DeCryptFile"  : args.DeCryptFile
}
#Text
def TextToBin(Msg: str, encoding="utf-8") -> str:
    return ' '.join(format(b, '08b') for b in Msg.encode(encoding))

def BinToText(Msg: str, encoding="utf-8") -> str:
    bytes_list = [int(byte, 2) for byte in Msg.split()]
    return bytes(bytes_list).decode(encoding)

def TextToHex(Msg: str, encoding="utf-8") -> str:
    return Msg.encode(encoding).hex()

def HexToText(Msg: str, encoding="utf-8") -> str:
    return bytes.fromhex(Msg).decode(encoding)

def Show(Message):
        for char in Message:
            print(f"[bold][turquoise2]{char}[/bold][/turquoise2]", end='')
            time.sleep(0.07)
        print()

def get_aes_key(password: str, salt: bytes, iterations: int = 200_000) -> bytes:
    return PBKDF2(password, salt, dkLen=32,count=iterations,hmac_hash_module=SHA256)

def encrypt(Message: str) -> str:
    password = input("Enter crypto key: ")
    salt = os.urandom(16)
    key = get_aes_key(password, salt)

    cipher = AES.new(key, AES.MODE_GCM)
    cipherText, tag = cipher.encrypt_and_digest(Message.encode("utf-8"))

    data = salt + cipher.nonce + tag + cipherText
    return base64.b64encode(data).decode("utf-8")

def decrypt(enc_message: str) -> str:
    password = input("Enter crypto key: ")
    raw = base64.b64decode(enc_message)

    salt, nonce, tag, cipherText = raw[:16], raw[16:32], raw[32:48], raw[48:]
    key = get_aes_key(password, salt)

    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    plainText = cipher.decrypt_and_verify(cipherText, tag)
    return plainText.decode("utf-8")

def encrypt_file():
    password = input("Enter crypt key: ")
    filename = input("Enter path for file to encrypt: ")
    out_file = input("Enter path for out file: ")

    with open(filename, "rb") as f:
        data = f.read()

    salt = os.urandom(16)
    key = get_aes_key(password, salt)

    cipher = AES.new(key, AES.MODE_GCM)
    cipherText, tag = cipher.encrypt_and_digest(data)

    with open(out_file, "wb") as f:
        f.write(salt + cipher.nonce + tag + cipherText)

def decrypt_file():
    password = input("Enter crypt key: ")
    enc_file = input("Enter path for crypted file: ")
    out_file = input("Enter path for out file: ")

    with open(enc_file, "rb") as f:
        raw = f.read()

    salt, nonce, tag, cipherText = raw[:16], raw[16:32], raw[32:48], raw[48:]
    key = get_aes_key(password, salt)

    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    data = cipher.decrypt_and_verify(cipherText, tag)

    with open(out_file, "wb") as f:
        f.write(data)

try:
    if Funcs["EnCryptFile"] == True:
        encrypt_file()
        exit(0)

    elif Funcs["DeCryptFile"] == True:
        decrypt_file()
        exit(0)
    

    Msg = input("Enter Message: ")
    if Funcs["MessageToBin"] == True:
        if Funcs["Show"] == True:
            Show(TextToBin(Msg))
        else:
            print(f"[turquoise2]{TextToBin(Msg)}[/turquoise2]", end='')

    elif Funcs["BinToMessage"] == True:
        if Funcs["Show"] == True:
            Show(BinToText(Msg))

        else:
            print(f"[turquoise2]{BinToText(Msg)}[/turquoise2]", end='')

    elif Funcs["MessageToHex"] == True:
        if Funcs["Show"] == True:
            Show(TextToHex(Msg))

        else:
            print(f"[turquoise2]{TextToHex(Msg)}[/turquoise2]", end='')

    elif Funcs["HexToMessage"] == True:
        if Funcs["Show"] == True:
            Show(HexToText(Msg))

        else:
            print(f"[turquoise2]{HexToText(Msg)}[/turquoise2]", end='')

    elif Funcs["EnCrypt"] == True:
        encrypted = encrypt(Msg)

        if Funcs["Show"] == True:
            Show(encrypted)
        else:
            print(f"[turquoise2]{encrypted}[/turquoise2]", end='')

    elif Funcs["DeCrypt"] == True:
        decrypted = decrypt(Msg)

        if Funcs["Show"] == True:
            Show(decrypted)
        else:
            print(f"[turquoise2]{decrypted}[/turquoise2]", end='')

except Exception as e:
    print(f"[red]Error {e}[/red]", end='')
