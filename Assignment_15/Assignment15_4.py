# lambda fun using reduce() which accept list of nos and return addition of all elements

from functools import reduce

Addition = lambda A, B : A + B

def main():
    Size = int(input("Enter a total number of elements: "))
    
    Data = []

    for i in range(Size):
        Num = int(input("Enter a number: "))
        Data.append(Num)

    print("Input Data: ",Data)

    RData = reduce(Addition, Data)
    print("Data after reduce: ",RData)

if __name__ == "__main__":
    main()