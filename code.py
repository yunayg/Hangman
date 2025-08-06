import random
MAX_MISSES = 5
words = ['apple', 'banana', 'orange', 'grape', 'lemon']
def play_game():
    secret = random.choice(words).upper()
    missed = []
    correct = []
    remaining = MAX_MISSES
    while True:
        print(f"\nRemaining chances: {remaining}/{MAX_MISSES}")
        display_board(missed, correct, secret)
        guess = input("Guess a letter: ").upper().strip()

        if guess in secret and guess not in correct:
            correct.append(guess)
        elif guess not in secret:
            missed.append(guess)
            remaining -= 1
            print(f"Wrong guess! You have {remaining} chances left.")
            if remaining <= 0:
                display_board(missed, correct, secret)
                print(f"Game over! The word was {secret}.")
                break
def display_board(missed, correct, secret):
    pass
