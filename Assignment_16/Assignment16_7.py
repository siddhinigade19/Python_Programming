# program which contains one fun that accept one no from user and return true if divisible by 5 otherwise return false
#Input: 8                   OUTPUT : FALSE
# INPUT : 25                OUTPUT : TRUE

def Divisible():
    Num = int(input("Enter a number : "))
    
    if(Num % 5 == 0):
        return True

    else:
        return False

Result = Divisible()

print(Result)