import random 

print("HANGMAN")
print("The games will be available soon!")
print("Game starting...")

words = ["python", "java", "javascript", "php"]

secret = random.choice(words)

hint = secret[:3] + "-" * (len(secret) - 3)


guess = input(f"Guess the word {hint}: ")



if guess == secret:
    print("You survived!")

else:
    print("You lost!")

