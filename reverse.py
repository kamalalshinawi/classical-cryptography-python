def reverse_text(text):
    result = ""
    i = len(text) - 1

    while i >= 0:
        result += text[i]
        i -= 1

    return result

def decrypt_text(text):
   return reverse_text(text)

text = input("Enter text: ")
encrypted_text = reverse_text(text)
print("Reversed:", encrypted_text)
print("Decrypted:", decrypt_text(encrypted_text))