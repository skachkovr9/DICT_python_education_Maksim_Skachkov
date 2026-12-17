import random

LEVELS = {
    1: "simple operations with numbers 2-9",
    2: "integral squares of 11-29",
}


def select_level():
    while True:
        print("Which level do you want? Enter a number:")

        for level, description in LEVELS.items():
            print(f"{level} - {description}")

        try:
            level = int(input("> "))

            if level in LEVELS:
                return level

        except ValueError:
            pass

        print("Incorrect format.")


def generate_task(level):
    if level == 2:
        number = random.randint(11, 29)
        return str(number), number ** 2

    a = random.randint(2, 9)
    b = random.randint(2, 9)
    operation = random.choice(["+", "-", "*"])

    if operation == "+":
        result = a + b
    elif operation == "-":
        result = a - b
    else:
        result = a * b

    return f"{a} {operation} {b}", result


def read_answer():
    while True:
        try:
            return int(input("> "))
        except ValueError:
            print("Incorrect format.")


def run_test(level):
    mark = 0

    for _ in range(5):
        task, result = generate_task(level)
        print(task)
        answer = read_answer()

        if answer == result:
            print("Right!")
            mark += 1
        else:
            print("Wrong!")

    return mark


def save_result(name, mark, level):
    with open("results.txt", "a", encoding="utf-8") as file:
        file.write(
            f"{name}: {mark}/5 in level {level} "
            f"({LEVELS[level]}).\n"
        )

    print('The results are saved in "results.txt".')


def main():
    level = select_level()
    mark = run_test(level)

    print(f"Your mark is {mark}/5.")
    print("Would you like to save your result to the file?")
    print("Enter yes or no.")

    if input("> ").strip().lower() in ("yes", "y"):
        print("What is your name?")
        name = input("> ")
        save_result(name, mark, level)


if __name__ == "__main__":
    main()
