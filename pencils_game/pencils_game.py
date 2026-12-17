from random import randint


def read_pencils():
    print("How many pencils would you like to use:")
    while True:
        value = input()
        if not value.isascii() or not value.isdecimal():
            print("The number of pencils should be numeric")
            continue
        count = int(value)
        if count > 0:
            return count
        print("The number of pencils should be positive")


def read_player():
    print("Who will be the first (John, Jack):")
    while True:
        player = input()
        if player in ("John", "Jack"):
            return player
        print("Choose between 'John' and 'Jack'")


def read_move(pencils):
    while True:
        value = input()
        if value not in ("1", "2", "3"):
            print("Possible values: '1', '2' or '3'")
        elif int(value) > pencils:
            print("Too many pencils were taken")
        else:
            return int(value)


def bot_move(pencils):
    if pencils == 1:
        return 1
    move = (pencils - 1) % 4
    if move == 0:
        return randint(1, 3)
    return move


def main():
    pencils = read_pencils()
    player = read_player()

    while pencils > 0:
        print("|" * pencils)
        if player == "Jack":
            print("Jack's turn:")
            taken = bot_move(pencils)
            print(taken)
        else:
            print("John's turn!")
            taken = read_move(pencils)

        pencils -= taken
        player = "Jack" if player == "John" else "John"

    print(f"{player} won!")


if __name__ == "__main__":
    main()
