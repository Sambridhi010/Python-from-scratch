# 
# sam=[2,3,4,3,4]
# sam.remove(4)
# print(sam)
# print(len(sam))

# coordinates=(12,15)
# print(coordinates[0])

# coordinates=(12,45,67)
# coordinates[0]=50
# print(coordinates)


# numbers={1,22,12,3,44,44,5,1}
# print(numbers)
# numbers.add(4)
# print(numbers)
# # numbers.remove(1)


# stud=['mina', 'reena', 'sheena','anna', 'reena', 'mina']
# unique_stud=set(stud)
# print(stud)
# print(unique_stud)

# name= "  Sam Neup "
# # name.strip()

# # name=name.capitalize()
# # name=name.lower()

# # name=name.split()
# # print(name)
# # print(name[0])
# # print(name[1])

# # fruits=['apple', 'mango', 'banana', 'kiwi', "orange"]
# # fruits.append('watermelon')
# # for i,j in enumerate(fruits):
# #     print(i,j)
# # fruits.pop()
# # print(fruits)

# # scores=[10,20,44,33,21]
# # scores.append(12)
# # print(scores)
# # lowest=min(scores)
# # scores.remove(min(scores))
# # print(scores)


# # for i,j in enumerate(scores):
# #     print(i,j)

# name= " Aarav Sharma "
# name.strip()
# print(name)
# name.lower()
# print(name)
# name.split()
# print(name)

# print(name[0])
# print(name[1])


# def add(a,b):
#     result=a+b
#     return result
# answer=add(5,3)
# print(answer)

def unique_items(items):
    unique=[]

    for item in items:
        if item not in unique:
            unique.appen(item)
    return unique