# print("hello world")

# name= "sambridhi"
# print({name})

# name=input("enter your name:")
# print("hello")
# print(name)

# print("hello"  + " Anisha")



# print("Hello"+"Anisha", sep="???")

# print("Hello" ,"sambridhi", sep="???")
# print("Anisha", "zuppi", sep="88999",)
# print(sep="???")

# print("Hello\nAnisha")
# print("She said \"hello\"")
# print("Hello\tAnisha")
# print("Hello\bAnisha")
# print("Hello\rAnisha")
# print("Hello\fAnisha")
# print("Hello\vAnisha")
# print("Hello\aAnisha")
# print("Hello\0Anisha")
# print("Hello\\\\Anisha")
# print("Hello \'Anisha\'")

# name = "Anisha"
# age = 20

# print("My name is"+ name, "and I am", age, "years old.")

#####Calculate age based on birth year and current year

birthyear=int(input("Enter your birth year: "))
currentyear=int(input("Enter the current year: "))
currentmonth=int(input("Enter the current month: "))
birthmonth=int(input("enter your birth month: "))
currentday=int(input("Enter the current day: "))
birthdaydate=int(input("enter your birth day: "))

age=currentyear-birthyear

if currentmonth<birthmonth:
    age=age-1
elif currentmonth==birthmonth and currentday<birthdaydate:
    age=age-1
print("Your age is:", age, "years old.")

