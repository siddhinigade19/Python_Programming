# lambda fun using filter() which accepts a list of nos and return the count of even 

Even = lambda num : num % 2 == 0

def main():
    Size = int(input("Enter total number of elements: "))

    Data = []

    for i in range(Size):
        Num = int(input("Enter a number: "))
        Data.append(Num)

    print("Input Data: ", Data)

    FData = list(filter(Even, Data))

    print("Data after filter: ", FData)

    print("Count of even numbers: ", len(FData))


if __name__ == "__main__":
    main()