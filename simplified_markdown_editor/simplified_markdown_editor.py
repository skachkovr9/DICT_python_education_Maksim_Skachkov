from pathlib import Path
from tempfile import NamedTemporaryFile


FORMATTERS = (
    "plain", "bold", "italic", "header", "link", "inline-code",
    "ordered-list", "unordered-list", "new-line",
)


def show_help():
    print("Available formatters:", *FORMATTERS)
    print("Special commands: !help !done")


def read_number(prompt, message, maximum=None):
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print(message)
            continue
        if number > 0 and (maximum is None or number <= maximum):
            return number
        print(message)


def format_text(command):
    if command == "new-line":
        return "\n"
    if command == "header":
        level = read_number("Level: ", "The level should be within the range of 1 to 6", 6)
        text = input("Text: ")
        return "#" * level + " " + text + "\n"
    if command == "link":
        label = input("Label: ")
        url = input("URL: ")
        label = label.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")
        url = url.replace(" ", "%20").replace("<", "%3C").replace(">", "%3E")
        url = url.replace("\\", "%5C").replace("(", "\\(").replace(")", "\\)")
        return f"[{label}]({url})"

    text = input("Text: ")
    if command == "inline-code":
        marker = "`"
        while marker in text:
            marker += "`"
        if text.startswith("`") or text.endswith("`") or (
            text.startswith(" ") and text.endswith(" ") and text.strip()
        ):
            text = " " + text + " "
    else:
        marker = {"plain": "", "bold": "**", "italic": "*"}[command]
    return marker + text + marker


def format_list(command):
    count = read_number("Number of rows: ", "The number of rows should be greater than zero")
    rows = []
    for index in range(1, count + 1):
        text = input(f"Row #{index}: ")
        prefix = f"{index}. " if command == "ordered-list" else "* "
        rows.append(prefix + text + "\n")
    return "".join(rows)


def save_document(document):
    target = Path("output.md")
    temp = None
    try:
        with NamedTemporaryFile("w", dir=".", encoding="utf-8", delete=False) as file:
            temp = Path(file.name)
            file.write(document)
        temp.replace(target)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def main():
    document = ""
    while True:
        command = input("Choose a formatter: ")
        if command == "!done":
            try:
                save_document(document)
            except OSError as error:
                print(f"Cannot save output.md: {error}")
                continue
            break
        if command == "!help":
            show_help()
            continue
        if command == "line-break":
            command = "new-line"
        if command not in FORMATTERS:
            print("Unknown formatting type or command")
            continue
        if command in ("header", "ordered-list", "unordered-list") and document and not document.endswith("\n"):
            document += "\n"
        if command in ("ordered-list", "unordered-list"):
            document += format_list(command)
        else:
            document += format_text(command)
        print(document, end="" if document.endswith("\n") else "\n")


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        pass
