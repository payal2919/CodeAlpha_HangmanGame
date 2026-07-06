import random

words = ["apple", "banana", "grapes", "orange", "mango"]


word = random.choice(words)


hidden_word = ["_"] * len(word)


wrong_guesses = 0
max_wrong_guesses = 6

guessed_letters = []

print("----Welcome to Hangman Game----")


while wrong_guesses < max_wrong_guesses and "_" in hidden_word:

    print("\nWord: ", " ".join(hidden_word))
    print("Wrong guesses left:", max_wrong_guesses - wrong_guesses)
    print("Guessed letters:", " ".join(guessed_letters))

    
    guess = input("Enter a letter: ").lower().strip()

   
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

   
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    
    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                hidden_word[i] = guess
        print("Correct Guess!")
    else:
        wrong_guesses += 1
        print("Wrong Guess!")


print("\n----------------------------")

if "_" not in hidden_word:
    print("Congratulations! You Won!")
    print("The word was:", word)
else:
    print("Game Over!")
    print("The correct word was:", word)

print("----------------------------")