RECIPES = {
    "1": (250, 0, 16, 4),
    "2": (350, 75, 20, 7),
    "3": (200, 100, 12, 6),
}
ACTION = "Write action (buy, fill, take, remaining, exit):"
BUY = "What do you want to buy? 1 - espresso, 2 - latte, 3 - cappuccino, back – to main menu:"
FILL = (
    ("water", "Write how many ml of water do you want to add:"),
    ("milk", "Write how many ml of milk do you want to add:"),
    ("coffee beans", "Write how many grams of coffee beans do you want to add:"),
    ("disposable cups", "Write how many disposable cups of coffee do you want to add:"),
)


class CoffeeMachine:
    def __init__(self):
        self.stock = {"water": 400, "milk": 540, "coffee beans": 120, "disposable cups": 9}
        self.money = 550
        self.state = "action"
        self.fill_index = 0

    def prompt(self):
        if self.state == "buy":
            return BUY
        if self.state == "fill":
            return FILL[self.fill_index][1]
        return ACTION

    def remaining(self):
        print("The coffee machine has:")
        for name, amount in self.stock.items():
            print(f"{amount} of {name}")
        print(f"{self.money} of money")

    def take(self):
        print(f"I gave you {self.money}")
        self.money = 0

    def buy(self, choice):
        water, milk, beans, price = RECIPES[choice]
        needed = {"water": water, "milk": milk, "coffee beans": beans, "disposable cups": 1}
        for name, amount in needed.items():
            if self.stock[name] < amount:
                print(f"Sorry, not enough {name}!")
                return

        for name, amount in needed.items():
            self.stock[name] -= amount
        self.money += price
        print("I have enough resources, making you a coffee!")

    def fill(self, value):
        try:
            amount = int(value)
        except ValueError:
            return
        if amount < 0:
            return
        name = FILL[self.fill_index][0]
        self.stock[name] += amount
        self.fill_index += 1
        if self.fill_index == len(FILL):
            self.fill_index = 0
            self.state = "action"

    def process_input(self, value):
        if self.state == "buy":
            if value == "back":
                self.state = "action"
            elif value in RECIPES:
                self.buy(value)
                self.state = "action"
        elif self.state == "fill":
            self.fill(value)
        elif self.state == "action":
            if value in ("buy", "fill", "exit"):
                self.state = value
            elif value == "take":
                self.take()
            elif value == "remaining":
                self.remaining()


def main():
    machine = CoffeeMachine()
    while machine.state != "exit":
        print(machine.prompt())
        try:
            value = input()
        except EOFError:
            break
        machine.process_input(value)


if __name__ == "__main__":
    main()
