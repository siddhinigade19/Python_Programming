# program which accept one number and check whether it is palindrome or not

num = int(input("Enter one number: "))

temp = num
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

if temp == rev:
    print("Number is Palindrome")

else:
    print("Number is not Palindrome")