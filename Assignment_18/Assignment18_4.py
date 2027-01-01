# program which accept N nos from user and store into List. accept one no from user and return frequency of that no
# Input : 13    5   45  7   4   56  5   34  2   5   65
# Elements to search : 5
# Output : 3

def Frequency(Arr, No):
    count = 0

    for i in Arr:
        if i == No:
            count = count + 1

    return count


def main():
    size = int(input("Enter number of elements: "))

    Arr = []

   

    for i in range(size):
        num = int(input("Enter number: "))
        Arr.append(num)

    No = int(input("Enter element to search: "))

    Ret = Frequency(Arr, No)

    print("Frequency is:", Ret)


if __name__ == "__main__":
    main()