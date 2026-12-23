# program which accept one number and print binary equivalent

num = int(input("Enter one number: "))

binary = ""

while num > 0:
    digit = num % 2
    binary = str(digit) + binary
    num = num // 2

print("Binary equivalent:", binary)