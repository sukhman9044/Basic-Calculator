#This is a simple calculator +,-,*,/
#By:Sukhman

#operator +,-,*,/
op = input("Enter Number Operator (+ - * /):")

#top operand
num1 = float(input("Enter the 1st number:"))

#bottom operand
num2 = float(input("Enter the 2nd number:"))

if op == "+":
    result = num1 + num2
    print(round(result, 3))
elif op == "-":
    result = num1 - num2
    print(round(result, 3))
elif op == "*":
    result = num1 * num2
    print(round(result, 3))
elif op == "/":
    result = num1 / num2
    print(round(result, 3))
else:
    print(f"{op} is not a valid operator!!!!")




