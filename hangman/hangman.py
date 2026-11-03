from random import choice
from string import ascii_lowercase

WORDS = ["python", "java", "javascript", "php"]


def play():
    word = choice(WORDS)
    guessed = set()
    lives = 8

    while lives > 0:
        print()
        print("".join(c if c in guessed else "-" for c in word))
        letter = input("Input a letter: ")
        if len(letter) != 1:
            print("You should input a single letter")
            continue
        if letter not in ascii_lowercase:
            print("Please enter a lowercase English letter")
            continue
        if letter in guessed:
            print("You've already guessed this letter")
            continue

        guessed.add(letter)
        if letter not in word:
            print("That letter doesn't appear in the word")
            lives -= 1
        elif set(word) <= guessed:
            print(f"You guessed the word {word}!")
            print("You survived!")
            return True

    print("You lost!")
    return False


def main():
    print("HANGMAN")
    wins = losses = 0
    while True:
        action = input('Type "play" to play the game, "exit" to quit: ')
        if action == "exit":
            return wins, losses
        if action == "play":
            if play():
                wins += 1
            else:
                losses += 1


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        pass
