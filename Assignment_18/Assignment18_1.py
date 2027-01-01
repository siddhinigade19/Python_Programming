# program which accept N nos from users and store in list. return addition of all elemtns from list
# Input Elements: 13    5   45  7   4   56
# Output: 130

num = int(input("Enter number of elements: "))

Data = []
sum = 0

for i in range(num):
    value = int(input("Enter a number: "))
    Data.append(value)
    sum = sum + value

print("Number of elements are: ",Data)
print("Addition is: ",sum)