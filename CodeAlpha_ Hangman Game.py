import random
# Predefined list of words
words = ["algorithm", "flow chart", "Code", "psedo code", "debugging"]
# Randomly choose a word
word_to_guess = random.choice(words)
guessed_letters = []
attempts_left = 6
print("Welcome to Hangman!")
print("Hint: The word is related to programming language.")
# Game loop
while attempts_left > 0:
    # Display current progress
    display_word = ""
    for letter in word_to_guess:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"
    print("\nWord:", display_word)

    # Check win condition
    if "_" not in display_word:
        print(" Congratulations! You guessed the word:", word_to_guess)
        break

    # Player input
    guess = input("Enter a letter: ").lower()

    # Validate guess
    if guess in guessed_letters:
        print("You already guessed that letter.")
    elif guess in word_to_guess:
        guessed_letters.append(guess)
        print(" Good guess!")
    else:
        guessed_letters.append(guess)
        attempts_left -= 1
        print(f" Wrong guess! Attempts left: {attempts_left}")

# Lose condition
if attempts_left == 0:
    print("Game Over! The word was:", word_to_guess)
