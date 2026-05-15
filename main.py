english_freq = {
    'e': 12.7, 't': 9.1, 'a': 8.2, 'o': 7.5, 'i': 7.0,
    'n': 6.7, 's': 6.3, 'h': 6.1, 'r': 6.0, 'd': 4.3,
    'l': 4.0, 'c': 2.8, 'u': 2.8, 'm': 2.4, 'w': 2.4,
    'f': 2.2, 'g': 2.0, 'y': 2.0, 'p': 1.9, 'b': 1.5,
    'v': 1.0, 'k': 0.8, 'j': 0.15, 'x': 0.15, 'q': 0.10, 'z': 0.07
}

common_patterns = {
    "the": 10,
    "and": 8,
    "ing": 7,
    "ion": 6,
    "th": 5,
    "he": 5,
    "er": 4,
    "ou": 4,
}


def decrypt_caesar(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')

            letter_num = ord(char) - base
            shifted = (letter_num - shift) % 26

            result += chr(shifted + base)
        else:
            result += char

    return result


def score_text(text):
    score = 0

    lower = text.lower()

    # score based on letter frequency
    for char in lower:
        if char in english_freq:
            score += english_freq[char]

    # bonus points for common English patterns
    for pattern, points in common_patterns.items():
        score += lower.count(pattern) * points

    return score


def crack_caesar(text):
    best_score = -1
    best_shift = 0
    best_text = ""

    for shift in range(26):
        decrypted = decrypt_caesar(text, shift)

        score = score_text(decrypted)

        if score > best_score:
            best_score = score
            best_shift = shift
            best_text = decrypted

    return best_shift, best_text, best_score


while True:
    text = input("\nEnter encrypted text (-1 to quit): ")

    if text == "-1":
        print("Goodbye!")
        break

    shift, plaintext, score = crack_caesar(text)

    print("\nBest guess:")
    print("Shift:", shift)
    print("Text:", plaintext)
    print("Score:", score)