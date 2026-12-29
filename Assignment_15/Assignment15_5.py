# lambda fun using reduce() which accept list of nos and return maximum of all elements

from functools import reduce

Maximum = lambda A, B : A if A > B else B

def main():
    Size = int(input("Enter a total number of elements: "))
    
    Data = []

    for i in range(Size):
        Num = int(input("Enter a number: "))
        Data.append(Num)

    print("Input Data: ",Data)

    RData = reduce(Maximum, Data)
    print("Data after reduce: ",RData)

if __name__ == "__main__":
    main()