# lambda fun using map() which accept list of nos and return list of square of each no

Square = lambda num : num * num

Increment = lambda num : num + 1

def main():
    Size = int(input("Enter number of elements: "))

    Data = []

    for i in range(Size):
        Num = int(input("Enter a number: "))
        Data.append(Num)

    print("Input Data: ",Data)

    FData = list(filter(Square, Data))
    
    print("Data after filter: ",FData)

    FData = list(map(Square, Data))
        
    print("Data after map: ",FData)
    
    MData = list(map(Increment, FData))
    
    print("Data after Increment: ",MData)
    

if __name__ =="__main__":
    main()