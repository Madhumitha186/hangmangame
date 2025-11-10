import random
word_list = ["apple", "tiger", "robot", "train", "beach"]
chosen_word = random.choice(word_list)
guessed_letters = []
wrong_guesses = 0
max_guesses = 6
def display_word():
    display = ""
    for letter in chosen_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()
print("🎮 Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print(f"You have {max_guesses} wrong guesses allowed.\n")
while wrong_guesses < max_guesses:
    print("Word:", display_word())
    guess = input("Enter a letter: ").lower()
    if not guess.isalpha() or len(guess) != 1:
        print("❌ Please enter only a single alphabet letter.\n")
        continue
    if guess in guessed_letters:
        print("⚠ You already guessed that letter.\n")
        continue
    guessed_letters.append(guess)
    if guess in chosen_word:
        print("✅ Good guess!\n")
        if all(letter in guessed_letters for letter in chosen_word):
            print("🎉 Congratulations! You guessed the word:", chosen_word)
            break
    else:
        wrong_guesses += 1
        print(f"❌ Wrong guess! You have {max_guesses - wrong_guesses} tries left.\n")
else:
    print("💀 Game Over! The word was:", chosen_word)