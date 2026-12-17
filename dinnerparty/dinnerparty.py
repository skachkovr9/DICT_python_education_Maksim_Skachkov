from decimal import Decimal
from random import choice


def split_bill(friends, total, lucky=None):
    payers = len(friends) - (lucky is not None)
    share = round(total / payers, 2) if payers else 0
    amount = int(share) if share == int(share) else float(share)
    for name in friends:
        friends[name] = 0 if name == lucky else amount


def main():
    print("Enter the number of friends joining (including you):")
    try:
        count = int(input())
    except ValueError:
        count = 0

    if count <= 0:
        print("No one is joining for the party")
        return

    print("Enter the name of every friend (including you), each on a new line:")
    friends = {}
    for _ in range(count):
        friends[input()] = 0

    print("Enter the total amount:")
    total = Decimal(input())
    split_bill(friends, total)

    print('Do you want to use the "Who is lucky?" feature? Write Yes/No:')
    if input() == "Yes":
        lucky = choice(list(friends))
        print(f"{lucky} is the lucky one!")
        split_bill(friends, total, lucky)
    else:
        print("No one is going to be lucky")
    print(friends)


if __name__ == "__main__":
    main()
