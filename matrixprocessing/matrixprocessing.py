from fractions import Fraction


def number(text):
    try:
        return int(text)
    except ValueError:
        return Fraction(text)


def read_matrix(name="matrix", size_prompt=None):
    rows, cols = map(int, input(size_prompt or f"Enter size of {name}: ").split())
    if rows < 1 or cols < 1:
        raise ValueError
    print(f"Enter {name}:")
    matrix = []
    for _ in range(rows):
        row = list(map(number, input().split()))
        if len(row) != cols:
            raise ValueError
        matrix.append(row)
    return matrix


def add(a, b):
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        raise ValueError
    return [[x + y for x, y in zip(r, s)] for r, s in zip(a, b)]


def scale(matrix, constant):
    return [[x * constant for x in row] for row in matrix]


def multiply(a, b):
    if len(a[0]) != len(b):
        raise ValueError
    columns = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col)) for col in columns] for row in a]


def transpose(matrix, mode):
    if mode == "1":
        return [list(col) for col in zip(*matrix)]
    if mode == "2":
        return [list(col) for col in zip(*matrix[::-1])][::-1]
    if mode == "3":
        return [row[::-1] for row in matrix]
    if mode == "4":
        return matrix[::-1]
    raise ValueError


def square_copy(matrix):
    if any(len(row) != len(matrix) for row in matrix):
        raise ValueError
    return [list(map(Fraction, row)) for row in matrix]


def pivot_row(rows, col):
    return next((i for i in range(col, len(rows)) if rows[i][col] != 0), None)


def determinant(matrix):
    rows = square_copy(matrix)
    det = 1
    for col in range(len(rows)):
        pivot = pivot_row(rows, col)
        if pivot is None:
            return 0
        if pivot != col:
            rows[col], rows[pivot] = rows[pivot], rows[col]
            det = -det
        det *= rows[col][col]
        for i in range(col + 1, len(rows)):
            if rows[i][col]:
                factor = rows[i][col] / rows[col][col]
                for j in range(col, len(rows)):
                    rows[i][j] -= factor * rows[col][j]
    return det.numerator if det.denominator == 1 else det


def inverse(matrix):
    rows = square_copy(matrix)
    n = len(rows)
    for i, row in enumerate(rows):
        row.extend(int(i == j) for j in range(n))

    for col in range(n):
        pivot = pivot_row(rows, col)
        if pivot is None:
            return None
        rows[col], rows[pivot] = rows[pivot], rows[col]
        divisor = rows[col][col]
        rows[col] = [value / divisor for value in rows[col]]
        for i in range(n):
            if i == col or rows[i][col] == 0:
                continue
            factor = rows[i][col]
            rows[i] = [x - factor * y for x, y in zip(rows[i], rows[col])]
    return [row[n:] for row in rows]


def calculate(choice):
    if choice in ("1", "3"):
        a = read_matrix("first matrix")
        b = read_matrix("second matrix")
        return add(a, b) if choice == "1" else multiply(a, b)
    if choice == "2":
        matrix = read_matrix()
        return scale(matrix, number(input("Enter constant: ")))
    if choice == "4":
        print("1. Main diagonal")
        print("2. Side diagonal")
        print("3. Vertical line")
        print("4. Horizontal line")
        mode = input("Your choice: ").strip()
        if mode not in ("1", "2", "3", "4"):
            raise ValueError
        return transpose(read_matrix(size_prompt="Enter matrix size: "), mode)
    if choice == "5":
        return [[determinant(read_matrix(size_prompt="Enter matrix size: "))]]
    if choice == "6":
        return inverse(read_matrix(size_prompt="Enter matrix size: "))
    raise ValueError


def number_text(value, for_inverse=False):
    if isinstance(value, int):
        return str(value)
    if value.denominator == 1:
        return str(value.numerator) + ("" if for_inverse else ".0")

    # A reduced fraction terminates in base ten only for factors 2 and 5.
    rest = value.denominator
    for factor in (2, 5):
        while rest % factor == 0:
            rest //= factor

    sign = "-" if value < 0 else ""
    whole, remainder = divmod(abs(value.numerator), value.denominator)
    digits = []
    significant = 0
    while remainder:
        digit, remainder = divmod(remainder * 10, value.denominator)
        digits.append(str(digit))
        if digit or significant:
            significant += 1
        if rest != 1 and significant >= (2 if for_inverse else 16):
            break
    decimal = "".join(digits).rstrip("0")
    return sign + str(whole) + ("." + decimal if decimal else "")


def main():
    while True:
        print("1. Add matrices")
        print("2. Multiply matrix by a constant")
        print("3. Multiply matrices")
        print("4. Transpose matrix")
        print("5. Calculate a determinant")
        print("6. Inverse matrix")
        print("0. Exit")
        try:
            choice = input("Your choice: ").strip()
            if choice == "0":
                break
            result = calculate(choice)
            if result is None:
                print("This matrix doesn't have an inverse.")
                continue
            print("The result is:")
            for row in result:
                print(*(number_text(x, choice == "6") for x in row))
        except (ValueError, ZeroDivisionError, OverflowError):
            print("The operation cannot be performed.")
        except EOFError:
            break


if __name__ == "__main__":
    main()
