#Tyler Forward
#3/23/26



#OR Logic
print("-----------This is the OR Logic section---------")

student_id_card = input("Do you have a Student ID Card? Y / N...")
library_card = input("Do you have a Library Card? Y / N...")

if student_id_card == "Y" or library_card == "Y":
    print("Come in, please remain quiet")
else:
    print("A Student ID Card or Library Card is required to enter, sorry")

