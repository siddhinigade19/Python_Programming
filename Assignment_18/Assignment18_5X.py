import Assignment18_5

def ListPrime(Arr):
    sum = 0

    for i in Arr:
        if Assignment18_5.ChkPrime(i):
            sum = sum + i

    return sum


def main():
    Arr = []
    size = int(input("Enter number of elements: "))

    for i in range(size):
        Arr.append(int(input("Enter number: ")))

    Ret = ListPrime(Arr)
    print("Addition of prime nos: ",Ret)


if __name__ == "__main__":
    main()