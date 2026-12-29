# lambda fun using filter() which accept list of strings and returns a list of strings having length greater than 5

CheckLength = lambda str : len(str) > 5

def main():
    Size = int(input("Enter total number of strings: "))

    Data = []

    for i in range(Size):
        Str = input("Enter a string: ")
        Data.append(Str)

    print("Input Data: ", Data)

    FData = list(filter(CheckLength, Data))

    print("Data after filter: ", FData)


if __name__ == "__main__":
    main()