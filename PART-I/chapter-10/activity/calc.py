while True:
    num1 = input('Number 1: ')
    num2 = input('Number 2: ')
    
    try:
        output = int(num1) + int(num2)
    except ValueError:
        print('You must enter a number') 
        
    else:
        print(output)
        