# #word frequency cointer

# sentence=input("enter a sentence")
# words=sentence.lower().split()
# frequency={}


# for word in words:
#     if word in frequency:
#         frequency[word]+=1

#     else:
#         frequency[word]=1

# for key,value in frequency.items():
#     print(key, value)



#Safe lookup menu
prod_name = input("Enter the name of the product: ").lower()

products = [
    {"name": "pizza", "price": 200},
    {"name": "yoghurt", "price": 85}
]

found = False

for product in products:
    if product["name"] == prod_name:
        print("Price:", product["price"])
        found = True
        break

if not found:
    print("Doesn't exist")