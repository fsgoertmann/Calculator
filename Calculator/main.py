def add(total):
    a, b = get_values(total)
    return a + b


def subtract(total):
    a, b = get_values(total)
    return a - b


def multiply(total):
    a, b = get_values(total)
    return a * b


def divide(total):
    a, b = get_values(total)
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return a


def get_values(total):
    if total is None:
        value1 = float(input("Choose a first value: "))
    else:
        value1 = total
    value2 = float(input("Choose a second value: "))
    return value1, value2


def show_menu():
    print("\n=== Calculator ===")
    print("1 - Add")
    print("2 - Subtract")
    print("3 - Multiply")
    print("4 - Divide")
    print("5 - Clear")
    print("0 - Exit")


def main():
    calc = -1
    total = None
    while calc != 0:
        show_menu()

        try:
            calc = int(input("Choose an operation: "))
        except ValueError:
            print("Invalid input")
            continue

        match calc:
            case 1:
                total = add(total)
            case 2 :
                total = subtract(total)
            case 3:
                total = multiply(total)
            case 4:
                total = divide(total)
            case 5:
                total = None
                print("Calculator cleared.")
            case 0:
                print("Goodbye!")
            case _:
                print("Invalid option.")

        if total is not None and calc != 0:
            print(f"Total: {total}")


if __name__ == '__main__':
    main()