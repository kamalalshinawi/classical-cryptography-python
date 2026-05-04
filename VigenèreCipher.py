def generate_key(text, key):
    key = list(key)
    full_key = ""
    j = 0

    for char in text:
        if char.isalpha():
            full_key += key[j % len(key)]
            j += 1
        else:
            full_key += char

    return full_key


def encrypt(text, key):
    result = ""
    full_key = generate_key(text, key)

    print("\nPlaintext :", text)
    print("Key       :", full_key)

    for i in range(len(text)):
        char = text[i]
        k = full_key[i]

        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shift = ord(k.lower()) - ord('a')

            new_char = chr((ord(char) - base + shift) % 26 + base)
            result += new_char
        else:
            result += char

    return result


def decrypt(text, key):
    result = ""
    full_key = generate_key(text, key)

    for i in range(len(text)):
        char = text[i]
        k = full_key[i]

        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shift = ord(k.lower()) - ord('a')

            new_char = chr((ord(char) - base - shift) % 26 + base)
            result += new_char
        else:
            result += char

    return result


text = input("Enter text: ")
key = input("Enter key: ")

enc = encrypt(text, key)
print("Encrypted:", enc)

dec = decrypt(enc, key)
print("Decrypted:", dec)