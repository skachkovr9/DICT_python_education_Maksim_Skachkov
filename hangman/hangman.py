import random 

print("HANGMAN")
print("The games will be available soon!")
print("Game starting...")

words = ["python", "java", "javascript", "php"]

secret = random.choice(words)

guess = input("Guess a word: ")



if guess == secret:
    print("You survived!")

else:
    print("You lost!")
