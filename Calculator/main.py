def add(total):
    a, b = ipt(total)
    return a + b
def subtract(total):
    a, b = ipt(total)
    return a - b
def multiply(total):
    a, b = ipt(total)
    return a * b
def divide(total):
    a, b = ipt(total)
    return a / b

def ipt(total):
    if total > 0:
        value1 = int(total)
    else:
        value1 = float(input("Choose a first value: "))
    value2 = float(input("Choose a second value: "))
    return value1, value2

def main():
    calc = 1
    total = 0
    while calc != 0:
        calc = int(input("Choose a operation (1 - Add, 2 - Subtract, 3 - Multiply, 4 - Divide, 5 - Clear, 0 - Exit): "))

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
                total = 0

        print(total)
    print("Goodbye!")

if __name__ == '__main__':
    main()