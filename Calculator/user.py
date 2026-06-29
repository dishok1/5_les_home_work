import calculator

num1 = int(input("Введіть перше число: "))
operation = input("Введіть операцію (+, -, *, /): ")
num2 = int(input("Введіть друге число: "))

if operation == "+":
    print("Результат:", calculator.add(num1, num2))

elif operation == "-":
    print("Результат:", calculator.subtract(num1, num2))

elif operation == "*":
    print("Результат:", calculator.multiply(num1, num2))

elif operation == "/":
    print("Результат:", calculator.divide(num1, num2))

else:
    print("Невідома операція!")
