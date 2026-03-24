#Tyler Forward
#3/23/26



#AND Logic
print("-----------This is the AND Logic section---------")

test = float(input("Enter your Test score: "))
atend = float(input("Enter your attendance percentage, without the percent symbol: "))

if test >= 70 and atend >= 80:
    print("Congrats, you have PASSED")
else:
    print("I'm sorry, you have FAILED")
