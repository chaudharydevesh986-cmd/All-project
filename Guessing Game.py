import random

easy_words = ["apple", "train", "tiger", "money", "india"]
medium_words = ["python", "bottle", "monkey", "planet", "laptop"]
hard_words = ["elephant", "diamond", "umbrella", "computer", "mountain"]

print("Welcome to the password guessing game")
print("Choose a difficulty level: easy, medium, or hard")
level = input('Enter difficulty: ').lower()  # Fixed: .low() to .lower()

# Fixed: Typo in "meduim" to match variable name "medium_words"
if level == "easy":
    secret = random.choice(easy_words)
elif level == "medium":  
    secret = random.choice(medium_words)
elif level == "hard":
    secret = random.choice(hard_words)
else:
    print("Invalid choice. Defaulting to easy level")
    secret = random.choice(easy_words)

attempts = 0
print("\nGuess the secret password")

while True:
    guess = input("Enter your guess: ").lower()  # Fixed: .low() to .lower()
    attempts += 1
    
    if guess == secret:  # Fixed: Case sensitivity consistency for 'guess'
        print(f'Congratulations! You guessed it in {attempts} attempts.')
        break  # Fixed: Added break to actually end the game loop upon success
        
    hint = ""
    for i in range(len(secret)):  # Fixed: rang() to range()
        if i < len(guess) and guess[i] == secret[i]:  # Fixed: Case sensitivity consistency
            hint += guess[i]
        else:
            hint += "_"
            
    print("Hint:", hint)

print("Game Over")

