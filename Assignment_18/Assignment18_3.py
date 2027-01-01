# # program which accept N nos from user and store it into list. Return Minimum no from list
# Input: Number of elements: 4
# Input: 13   5    45   7
# OUTPUT : 7

num = int(input("Enter a number: "))

Data = []

for i in range(num):
    value = int(input("Enter a number: "))
    Data.append(value)

print("Minimum number is: ",min(Data))