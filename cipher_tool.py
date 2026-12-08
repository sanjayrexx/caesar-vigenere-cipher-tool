from collections import Counter

# Typical English letter frequencies, expressed as proportions
ENGLISH_FREQUENCIES = {
    "a": 0.08167, "b": 0.01492, "c": 0.02782, "d": 0.04253,
    "e": 0.12702, "f": 0.02228, "g": 0.02015, "h": 0.06094,
    "i": 0.06966, "j": 0.00153, "k": 0.00772, "l": 0.04025,
    "m": 0.02406, "n": 0.06749, "o": 0.07507, "p": 0.01929,
    "q": 0.00095, "r": 0.05987, "s": 0.06327, "t": 0.09056,
    "u": 0.02758, "v": 0.00978, "w": 0.02360, "x": 0.00150,
    "y": 0.01974, "z": 0.00074,
}


# ---------- CAESAR CIPHER ----------

def caesar_transform(text, shift):
    result = []

    for char in text:
        if "A" <= char <= "Z":
            result.append(chr((ord(char) - ord("A") + shift) % 26 + ord("A")))
        elif "a" <= char <= "z":
            result.append(chr((ord(char) - ord("a") + shift) % 26 + ord("a")))
        else:
            result.append(char)  # Keep spaces, numbers, and punctuation

    return "".join(result)


def caesar_encrypt(text, shift):
    return caesar_transform(text, shift)


def caesar_decrypt(text, shift):
    return caesar_transform(text, -shift)


def caesar_brute_force(ciphertext):
    return [
        (shift, caesar_decrypt(ciphertext, shift))
        for shift in range(26)
    ]


def letters_only(text):
    return [char.lower() for char in text if char.lower() in ENGLISH_FREQUENCIES]


def caesar_frequency_analysis(ciphertext):
    ciphertext_letters = letters_only(ciphertext)

    if not ciphertext_letters:
        raise ValueError("Enter ciphertext that contains English letters.")

    total_letters = len(ciphertext_letters)
    candidates = []

    # Try every possible Caesar decryption shift
    for shift in range(26):
        plaintext = caesar_decrypt(ciphertext, shift)
        counts = Counter(letters_only(plaintext))

        # Lower score means closer to typical English letter frequencies
        score = 0
        for letter, expected_frequency in ENGLISH_FREQUENCIES.items():
            observed_frequency = counts[letter] / total_letters
            score += (
                (observed_frequency - expected_frequency) ** 2
                / expected_frequency
            )

        candidates.append((score, shift, plaintext))

    return sorted(candidates)


# ---------- VIGENERE CIPHER ----------

def validate_vigenere_key(key):
    key = key.strip()
    allowed_letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

    if not key or any(char not in allowed_letters for char in key):
        raise ValueError("The key must contain English letters A-Z only.")

    return key.upper()


def vigenere_transform(text, key, direction):
    key = validate_vigenere_key(key)
    result = []
    key_index = 0

    for char in text:
        if "A" <= char <= "Z":
            base = ord("A")
        elif "a" <= char <= "z":
            base = ord("a")
        else:
            result.append(char)
            continue

        key_shift = ord(key[key_index % len(key)]) - ord("A")
        new_position = (ord(char) - base + direction * key_shift) % 26
        result.append(chr(new_position + base))
        key_index += 1  # Advance the key only for letters

    return "".join(result)


def vigenere_encrypt(text, key):
    return vigenere_transform(text, key, 1)


def vigenere_decrypt(text, key):
    return vigenere_transform(text, key, -1)


# ---------- INTERACTIVE MENU ----------

def ask_for_shift():
    while True:
        try:
            return int(input("Enter the shift number: "))
        except ValueError:
            print("Please enter a whole number.")


def main():
    while True:
        print("\n=== Caesar & Vigenere Cipher Tool ===")
        print("1. Caesar encrypt")
        print("2. Caesar decrypt")
        print("3. Caesar brute force (try all shifts)")
        print("4. Caesar frequency-analysis estimate")
        print("5. Vigenere encrypt")
        print("6. Vigenere decrypt")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        elif choice == "1":
            text = input("Enter plaintext: ")
            shift = ask_for_shift()
            print("Encrypted text:", caesar_encrypt(text, shift))

        elif choice == "2":
            text = input("Enter ciphertext: ")
            shift = ask_for_shift()
            print("Decrypted text:", caesar_decrypt(text, shift))

        elif choice == "3":
            ciphertext = input("Enter Caesar ciphertext: ")
            print("\n--- All possible shifts ---")
            for shift, plaintext in caesar_brute_force(ciphertext):
                print(f"Shift {shift:2d}: {plaintext}")

        elif choice == "4":
            ciphertext = input("Enter Caesar ciphertext: ")
            try:
                candidates = caesar_frequency_analysis(ciphertext)
                best_score, best_shift, best_plaintext = candidates[0]

                print(f"\nMost likely decryption shift: {best_shift}")
                print(f"Candidate plaintext: {best_plaintext}")
                print("\nTop 5 candidates (lower score is better):")

                for score, shift, plaintext in candidates[:5]:
                    print(f"Shift {shift:2d} | score {score:.4f} | {plaintext}")

                print(
                    "\nNote: frequency analysis is only an estimate. "
                    "Short messages may produce the wrong result."
                )
            except ValueError as error:
                print("Error:", error)

        elif choice in ("5", "6"):
            text = input("Enter the text: ")
            key = input("Enter the Vigenere key (letters A-Z): ")

            try:
                if choice == "5":
                    print("Encrypted text:", vigenere_encrypt(text, key))
                else:
                    print("Decrypted text:", vigenere_decrypt(text, key))
            except ValueError as error:
                print("Error:", error)

        else:
            print("Invalid option. Choose a number from 0 to 6.")


if __name__ == "__main__":
    main()