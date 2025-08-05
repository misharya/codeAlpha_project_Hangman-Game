import random

word_list = ["apple", "banana", "grape", "mango", "peach"]

# Choose a random word
word_to_guess = random.choice(word_list)
guessed_word = ["_"] * len(word_to_guess)
guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print("You have", max_attempts, "incorrect guesses allowed.\n")


while incorrect_guesses < max_attempts and "_" in guessed_word:
    print("Current word:", " ".join(guessed_word))
    print("Guessed letters:", ", ".join(guessed_letters))
    guess = input("Enter a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("Please enter a single alphabetical letter.\n")
        continue

    if guess in guessed_letters:
        print("You've already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess in word_to_guess:
        for i in range(len(word_to_guess)):
            if word_to_guess[i] == guess:
                guessed_word[i] = guess
        print("Good guess!\n")
    else:
        incorrect_guesses += 1
        print(f"Wrong guess! Attempts left: {max_attempts - incorrect_guesses}\n")

if "_" not in guessed_word:
    print("Congratulations! You guessed the word:", word_to_guess)
else:
    print("You've run out of guesses. The word was:", word_to_guess)
