#Tyler Forward
#3/23/26



#Relational Comparison Operators


num1 = float(input("Enter the first number: "))
calcfunc = input("Enter your desired function out of the following list: == | != | < | > | <= | >= |...")
num2 = float(input("Enter the second number: "))

if calcfunc == "==": result = num1 == num2
elif calcfunc == "!=": result = num1 != num2
elif calcfunc == "<":  result = num1 < num2
elif calcfunc == ">":  result = num1 > num2
elif calcfunc == "<=": result = num1 <= num2
elif calcfunc == ">=": result = num1 >= num2
else: result = "Invalid operator"

print(f"Result: {result}")
