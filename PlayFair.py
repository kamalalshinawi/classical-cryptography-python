def generate_matrix(key):
    key = key.lower().replace("j", "i")
    matrix = []
    used = set()

    for char in key:
        if char not in used and char.isalpha():
            matrix.append(char)
            used.add(char)

    for char in "abcdefghiklmnopqrstuvwxyz":
        if char not in used:
            matrix.append(char)

    return [matrix[i:i+5] for i in range(0, 25, 5)]


def find_pos(matrix, char):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == char:
                return i, j


def prepare_text(text):
    text = text.lower().replace("j", "i")
    text = "".join([c for c in text if c.isalpha()])

    pairs = [] # ["he", "ll", "ox", "x"] for "hello"
    i = 0

    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else 'x'

        if a == b:
            pairs.append(a + 'x')
            i += 1
        else:
            pairs.append(a + b)
            i += 2

    return pairs


def encrypt(text, key):
    matrix = generate_matrix(key)
    pairs = prepare_text(text)

    result = ""

    for pair in pairs:
        r1, c1 = find_pos(matrix, pair[0])
        r2, c2 = find_pos(matrix, pair[1])

        if r1 == r2:  # same row
            result += matrix[r1][(c1+1)%5]
            result += matrix[r2][(c2+1)%5]
        elif c1 == c2: # same column
            result += matrix[(r1+1)%5][c1]
            result += matrix[(r2+1)%5][c2]
        else: # rectangle
            result += matrix[r1][c2]
            result += matrix[r2][c1]

    return result


def decrypt(text, key):
    matrix = generate_matrix(key)
    pairs = [text[i:i+2] for i in range(0, len(text), 2)]

    result = ""

    for pair in pairs:
        r1, c1 = find_pos(matrix, pair[0])
        r2, c2 = find_pos(matrix, pair[1])

        if r1 == r2: # same row
            result += matrix[r1][(c1-1)%5]
            result += matrix[r2][(c2-1)%5]
        elif c1 == c2: # same column
            result += matrix[(r1-1)%5][c1]
            result += matrix[(r2-1)%5][c2]
        else: # rectangle
            result += matrix[r1][c2]
            result += matrix[r2][c1]

    return result


text = input("Enter text: ")
key = input("Enter key: ")

enc = encrypt(text, key)
print("Encrypted:", enc)

dec = decrypt(enc, key)
print("Decrypted:", dec)