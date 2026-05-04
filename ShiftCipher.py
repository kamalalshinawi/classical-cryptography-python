def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():  # only encrypt letters
            base = ord('A') if char.isupper() else ord('a')

            # convert letter → number (0–25)
            position = ord(char) - base

            # shift forward
            new_position = (position + shift) % 26

            # convert back → letter
            result += chr(new_position + base)
        else:
            result += char  # keep spaces/symbols as they are

    return result


def decrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')

            position = ord(char) - base

            # shift backward
            new_position = (position - shift) % 26

            result += chr(new_position + base)
        else:
            result += char

    return result



text = input("Enter text: ")
shift = int(input("Enter shift value: "))

encrypted = encrypt(text, shift)
print("Encrypted:", encrypted)

decrypted = decrypt(encrypted, shift)
print("Decrypted:", decrypted)