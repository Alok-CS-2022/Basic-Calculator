money = True
while money: 
    print("Welcome to a calculator")
    num1 = float(input("Enter a number : "))
    num2 = float(input("Enter another number : "))
    
    operation = input("What operation you want to perform : 1) Addition 2) Multiplication 3) Division 4) Subtraction ")
    
    if operation == "1": 
        result = num1 + num2 
        print(f"Result: {num1} + {num2} = {result}")
    elif operation == "2":
        result = num1 * num2 
        print(f"Result: {num1} × {num2} = {result}")
    elif operation == "3":
        if num2 == 0:
            print("Error: Cannot divide by zero!")
        else:
            result = num1 / num2
            print(f"Result: {num1} ÷ {num2} = {result}")
    elif operation == "4": 
        result = num1 - num2 
        print(f"Result: {num1} - {num2} = {result}")
    else:
        print("Invalid operation selected!")
        
     
    while True:
        status = input("Press 1 to continue or 0 to exit: ")
        if status == "1":
            break
        elif status == "0":
            print("Program ends")
            money = False
            break
        else:
            print("Invalid number entered")