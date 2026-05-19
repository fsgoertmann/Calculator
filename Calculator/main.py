from Operations.Operators import Operators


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
    a, b = None, None
    calc = -1
    total = None
    while calc != 0:
        show_menu()

        try:
            calc = int(input("Choose an operation: "))
        except ValueError:
            print("Invalid input")
            continue

        if 0 < calc < 5:
            a, b = get_values(total)
        match calc:
            case 1:
                total = Operators.add(a, b)
            case 2 :
                total = Operators.subtract(a, b)
            case 3:
                total = Operators.multiply(a, b)
            case 4:
                total = Operators.divide(a, b)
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