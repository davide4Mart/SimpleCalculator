def possibleOperations():
    print("Remember the possibile operations")
    print("To add: '+' or 'plus'")
    print("To sub: '-' or 'minus' or 'sub'")
    print("To multiplicate: '*' or 'x'")
    print("To divide: '/' or 'div'")
    print("To power: 'power' or 'pow' or '**'")
    print("To sqrt: 'sqrt'")
    print("To module: 'module'")

print("Welcome to the Python Calculator! Choose your operation carefully.")
id = 0
idErrors = 0
history = []
historyErrors = []

while True:

    error = False

    reuseResult = input("1 to use the last result for the operation, 2 to insert a new number : ")
    while True:
        if reuseResult == '1':
            num1 = result
            break
        elif reuseResult == '2':
            try:
                num1 = float(input("Insert first number : "))
                break
            except ValueError:
                print("Input not a number! Try again")
                continue
        else:
            print("Wrong input")
    
    try:
        num2 = float(input("Insert second number : "))
    except ValueError:
        print("Input not a number! Try again")
        continue

    possibleOperations()

    operation = input("Insert the mathematic operator : ").strip().lower()

    
    while True:
        try:
            decimals = int(input("Insert number of decimals for operation : "))
            break
        except:
            print("Wrong input")
            continue

    if operation == "+" or operation == "plus":
        result = round(num1 + num2, decimals)
        print(f"Sum of {num1} and {num2} is : {result}")
    elif operation == "-" or operation == 'minus' or operation == "sub":
        result = round(num1 - num2, decimals)
        print(f"Subtraction of {num1} and {num2} is : {result}")
    elif operation == "*" or operation == "x":
        result = round(num1 * num2, decimals)
        print(f"Multiplication of {num1} and {num2} is : {result}")
    elif operation == "/" or operation == "div":
        try:
            result = round(num1 / num2, decimals)
            print(f"Division of {num1} and {num2} is : {result}")
        except ZeroDivisionError:
            error = True
            strErrorDivisionZero = "Division for 0 is not possible!"
            print(strErrorDivisionZero)
    elif operation == "power" or operation == "pow" or operation == "**":
        result = round(num1 ** num2, decimals)
        print(f"Power of {num1} and {num2} is : {result}")  
    elif operation == "sqrt" or operation == "root":
        result = round(num1 ** (1 / num2), decimals)
        print(f"Sqrt of {num1} and {num2} is : {result}")    
    elif operation == "module":
        result = num1 % num2
        print(f"Module of {num1} and {num2} is : {result}")    
    else:
        error = True
        print("Input not valid! Try again")

    if error == False:
        history.append(f"{id} : {num1} {operation} {num2} = {result}")
        id += 1
    else:
        historyErrors.append(f"{idErrors} : {num1} {operation} {num2} [ERROR] : {strErrorDivisionZero}")
        idErrors += 1

    printHistory = input("Choose: 1 = last operation, 2 = full history, any other key = skip : ")

    if printHistory == '1':
        print(history[id - 1])
    elif printHistory == '2':
        for el in history:
            print(el)
            print("-" * 30)

    loop = input("Insert 1 to continue, otherwise any character .. ")

    if loop != '1':
        print("Goodbye")
        break