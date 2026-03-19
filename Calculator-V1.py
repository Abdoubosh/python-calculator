def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except:
            print("invalid number, try again")
        
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

while True:
    x = get_number("What's the first number? ")
    y = get_number("What's the second number? ")

    operation = input("Choose: add, subtract, multiply, divide: ").strip().lower()

    if operation == "add":
      result = add(x, y)
    elif operation == "subtract":
        result = subtract(x, y)
    elif operation == "multiply":
        result = multiply(x, y)
    elif operation == "divide":
        if y == 0:
            print("Cannot devide by 0")
            result= None
        else:
            result = divide(x, y)
    else:
        print("Invalid operation.")
        result = None

    if result is not None:
        print("Result:", result)

    again= input("press enter to continue or press 'exit' to stop ").strip().lower()

    if again == "exit" :
        break
