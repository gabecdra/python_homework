# Task 4
def make_hangman(secret_word):
    guesses = []
    
    def hangman_closure(letter):
        guesses.append(letter)
        display = ""
        for char in secret_word:
            if char in guesses:
                display += char
            else:
                display += "_"
        
        print(display)
        all_guessed = all(char in guesses for char in secret_word)
        return all_guessed
    
    return hangman_closure

# Main game implementation
if __name__ == "__main__":
    print("Welcome to Hangman!")
    print("=" * 40)
    secret = input("Enter the secret word: ").lower()
    hangman = make_hangman(secret)
    
    print("\n" + "=" * 40)
    print("Let's play! Guess the word.")
    print("=" * 40)
    
    # Play the game
    guessed_correctly = False
    while not guessed_correctly:
        guess = input("Guess a letter: ").lower()
        
        if len(guess) != 1:
            print("Please enter a single letter.")
            continue
        
        if not guess.isalpha():
            print("Please enter a letter.")
            continue
        
        guessed_correctly = hangman(guess)
    
    print("\n" + "=" * 40)
    print(f"Congratulations! You guessed the word: {secret}")
    print("=" * 40)