while True:
    try:
        n1 = int(input())
        op = input()
        n2 = int(input())
    except ValueError:
        print('Invalid input!')
        continue
    if op == "+":
        print(n1 + n2)
    elif op == "-":
        print(n1 - n2)
    elif op == "*":
        print(n1 * n2)
    elif op == "**":
        print(n1 ** n2)
    elif op == "/":
        try:
            print(n1 / n2)
        except ZeroDivisionError:
            print('Division by zero!')
    elif op == 'q':
        break
    else:
        print('Invalid operator!')
    
            
