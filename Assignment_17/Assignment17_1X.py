import arithmatic

Num1 = int(input("Enter first number: "))
Num2 = int(input("Enter second number: "))

Result = arithmatic.Add(Num1, Num2)
print("Addition is:", Result)

Result = arithmatic.Sub(Num1, Num2)
print("Subtraction is:", Result)

Result = arithmatic.Mult(Num1, Num2)
print("Multiplication is:", Result)

Result = arithmatic.Div(Num1, Num2)
print("Division is:", Result)

if __name__ == "__main__":
    main()
