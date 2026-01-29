import random
import string

# Display program information
print("\nThis is a secret code language program used to secure communication.\n")
print("-" * 100)


def encode(words):
    """
    Encode each word by adding random characters and
    moving the first character to the end.
    """
    result = []

    for word in words:
        # Encode only words with 3 or more characters
        if len(word) >= 3:
            # Generate random prefix and suffix to hide the word
            prefix = "".join(random.choices(string.ascii_letters, k=3))
            suffix = "".join(random.choices(string.ascii_letters, k=3))

            # Move first character to the end and attach random characters
            encoded_word = prefix + word[1:] + word[0] + suffix
            result.append(encoded_word)
        else:
            # Reverse short words
            result.append(word[::-1])

    return result


def decode(words):
    """
    Decode each encoded word by removing random characters
    and restoring the original character order.
    """
    result = []

    for word in words:
        # Decode only words that follow the encoded pattern
        if len(word) >= 3:
            # Remove random prefix and suffix
            core = word[3:-3]

            # Restore the original word
            decoded_word = core[-1] + core[:-1]
            result.append(decoded_word)
        else:
            # Reverse short words
            result.append(word[::-1])

    return result


while True:
    try:
        # Convert user input to integer (may raise ValueError)
        choice = int(input("\nEnter 0 for encoding, 1 for decoding: "))
    except ValueError:
        # Handle non-numeric input
        print("Error! Please enter only 0 or 1.")
        continue

    # Validate user choice
    if choice not in (0, 1):
        print("Please enter only 0 or 1.")
        continue

    # Read message from user
    message = input("Enter any message: ").strip()
    words = message.split()

    # Perform encoding or decoding based on user choice
    if choice == 0:
        result_words = encode(words)
    else:
        result_words = decode(words)

    # Combine processed words into final message
    final_message = " ".join(result_words)
    print(final_message)

    # Ask user whether to continue
    again = input("\nDo you want to encode or decode again? (yes/no): ").strip().lower()
    if again != "yes":
        print("\n\tThanks for using this program\n\n")
        break
