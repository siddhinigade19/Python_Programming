# lambda function using filter() which accept list of numbers and return list of no divisible by 3 and 5

Divisible = lambda num : num % 3 == 0 and num % 5 == 0

def main():

    Size = int(input("Enter a total number of elements: "))

    Data = []

    for i in range(Size):
        Num = int(input("Enter a number: "))
        Data.append(Num)

    print("Input Data: ",Data)
    
    FData = list(filter(Divisible, Data))

    print("Data after filter: ",FData)

if __name__ =="__main__":
    main()