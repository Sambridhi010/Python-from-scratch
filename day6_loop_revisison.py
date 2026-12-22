#to print from 1 to 10

# for i in range(1,11):
#     print(i)


#meow 5 times

# for i in range(1,6):
#     print("meow")


#reverse

# n=5
# while n>=1:
#     print(n)
#     n-=1
# print("blast off !")


 #even number print
# for i in range(2,21,2):
#     print(f"the even numbers are {i}")


# for i in range(2,21):
#     if (i%2==0):
#         print(i)


#suy m of numbers from 1 to 5
# n=1
# sum=1
# while n>=1 and n<=5:
#     print(sum)
#     n=n+1
#     sum=sum+n

#multiplication table 
# n=int(input("enter the number you want multiplication table of: "))
# for i in range(1,11):
#     print(f"{n}*{i} =",n*i)


#password checker
# password=input("ente the password: ")
# while password!="python123":
#     print("Wrong password")
#     password=input("enter password once again: ")
# print("access granted")

# n=int(input('enter the number of coffees you want: '))
# for i in range(1,n+1):
#     print(f"Making coffee {i}")
#     print(f"Coffee {i} is ready")

n=int(input("enter a number"))
while n!=7:
    print("wrong number guessed " \
    "Try again!")
    n=int(input("enter number once again"))
print("you got it!")   