#Tyler Forward
#3/23/26



#Combining AND/OR with Precedence
print("-----------This is the Combining AND/OR with Precedence section---------")

gpa = float(input("Please Enter your current GPA..."))
hours = float(input("Please Enter your current Volunteer Hours..."))
leadership = input("Have you had a Leadership role? Y / N...")

if gpa >= 3.5 and (hours >=50 or leadership == "Y"):
    print("Congrats on your Scholarship Eligibility!")
else:
    print("I'm sorry, you are not Eligible")

