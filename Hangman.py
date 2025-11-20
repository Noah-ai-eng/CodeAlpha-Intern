import random

def hangman():
    # Predefined list of 5 words
    words = ["python", "computer", "program", "hangman", "developer"]
    
    # Randomly select one word
    chosen_word = random.choice(words)
    guessed_letters = []        # Correct letters guessed
    incorrect_guesses = 0       # Count mistakes
    max_attempts = 6            # Player gets 6 wrong tries
    
    print("=== Welcome to Hangman ===")
    
    # Game continues until player wins or loses
    while incorrect_guesses < max_attempts:
        # Display the word with _ for letters not yet guessed
        display_word = ""
        for letter in chosen_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        
        print("\nWord:", display_word.strip())
        print("Incorrect guesses:", incorrect_guesses, "/", max_attempts)
        
        guess = input("Guess a letter: ").lower()
        
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue
        
        # If letter already guessed
        if guess in guessed_letters:
            print("You've already guessed that letter!")
            continue
        
        # Check the guessed letter
        if guess in chosen_word:
            guessed_letters.append(guess)
            print("Good guess!")
        else:
            incorrect_guesses += 1
            print("Wrong guess!")
        
        # Check if player has guessed all letters
        if all(letter in guessed_letters for letter in chosen_word):
            print("\n🎉 Congratulations! You guessed the word:", chosen_word)
            return
    
    # If player loses
    print("\n❌ Game Over! The word was:", chosen_word)

# Run the game
hangman()
