# program which accept N nos from user and store it into list. Return Maximum no from list
# Input: 13   5    45   7   4   56  34
# OUTPUT : 56

num = int(input("Enter a number: "))

Data = []

for i in range(num):
    value = int(input("Enter a number: "))
    Data.append(value)

print("Maximum number is: ",max(Data))