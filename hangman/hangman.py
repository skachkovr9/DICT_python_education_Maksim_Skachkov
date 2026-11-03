print("HANGMAN")
print("The games will be available soon!")
print("Game starting...")

secret = "python"

guess = input("Guess a word: ")

if guess == secret:
    print("You survived!")

else:
    print("You lost!")