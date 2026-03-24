#Tyler Forward
#3/23/26



#Basic Section Structure
print("-----------This is the Basic Section Structure section---------")

age = int(input("Enter your age..."))
if age >= 18:
    felon = input("Are you a Felon? Y / N...")
    if felon == "Y":
        print("You are ineligble to vote")

    else:
        print("You are eligible to vote.")
else:
    years_left = 18 - age 
    print("You are not eligible to vote")
    print(f"Please wait another {years_left} years to vote.")



#Relational Comparison Operators
print("-----------This is the Relational Comparison Operators section---------")

num1 = float(input("Enter the first number... "))
calcfunc = input("Enter your desired function out of the following list: == | != | < | > | <= | >= |...")
num2 = float(input("Enter the second number... "))

if calcfunc == "==": result = num1 == num2
elif calcfunc == "!=": result = num1 != num2
elif calcfunc == "<":  result = num1 < num2
elif calcfunc == ">":  result = num1 > num2
elif calcfunc == "<=": result = num1 <= num2
elif calcfunc == ">=": result = num1 >= num2
else: result = "Invalid"

print(f"Result: {num1} {calcfunc} {num2} is {result}")



#AND Logic
print("-----------This is the AND Logic section---------")

test = float(input("Enter your Test score... "))
atend = float(input("Enter your attendance percentage, without the percent symbol... "))

if test >= 70 and atend >= 80:
    print("Congrats, you have PASSED")
else:
    print("I'm sorry, you have FAILED")



#OR Logic
print("-----------This is the OR Logic section---------")

student_id_card = input("Do you have a Student ID Card? Y / N...")
library_card = input("Do you have a Library Card? Y / N...")

if student_id_card == "Y" or library_card == "Y":
    print("Come in, please remain quiet")
else:
    print("A Student ID Card or Library Card is required to enter, sorry")



#NOT Logic
print("-----------This is the NOT Logic section---------")

ban = input("Are you currently Banned? Y / N...")

if not ban =="Y":
    print("Welcome into the System")
else:
    print("You may not access the System")



#Combining AND/OR with Precedence
print("-----------This is the Combining AND/OR with Precedence section---------")

gpa = float(input("Please Enter your current GPA..."))
hours = float(input("Please Enter your current Volunteer Hours..."))
leadership = input("Have you had a Leadership role? Y / N...")

if gpa >= 3.5 and (hours >=50 or leadership == "Y"):
    print("Congrats on your Scholarship Eligibility!")
else:
    print("I'm sorry, you are not Eligible")
