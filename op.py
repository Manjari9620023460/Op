# add, subtract, two numbers

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

sum = num1 + num2
diff = num1 - num2
mult = num1 * num2

if num2 != 0:
    div = num1 / num2
else:
    div = "cannot divide by zero"

print("sum of two numbers:", sum)
print("difference of two numbers :", diff)
print("multiplication of two numbers :", mult)
print("Division of two numbers :", div)