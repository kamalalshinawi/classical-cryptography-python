import string

alphabet = string.ascii_lowercase
key = "qwertyuiopasdfghjklzxcvbnm"

# create maps
encrypt_map = {alphabet[i]: key[i] for i in range(26)}
decrypt_map = {key[i]: alphabet[i] for i in range(26)}


def encrypt(text):
    result = ""
    for char in text:
        if char.isalpha():
            lower = char.lower()
            new_char = encrypt_map[lower]
            result += new_char.upper() if char.isupper() else new_char
        else:
            result += char
    return result


def decrypt(text):
    result = ""
    for char in text:
        if char.isalpha():
            lower = char.lower()
            new_char = decrypt_map[lower]
            result += new_char.upper() if char.isupper() else new_char
        else:
            result += char
    return result


text = input("Enter text: ")
enc = encrypt(text)
print("Encrypted:", enc)
print("Decrypted:", decrypt(enc))