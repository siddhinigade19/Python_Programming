# lambda fun using filter() which accept list of nos and return list of even nos

Even = lambda num : num % 2 == 0

def main():

    Size = int(input("Enter a total number of elements: "))

    Data = []

    for i in range(Size):
        Num = int(input("Enter a number: "))
        Data.append(Num)

    print("Input Data: ",Data)
    
    FData = list(filter(Even, Data))

    print("Data after filter: ",FData)

if __name__ =="__main__":
    main()