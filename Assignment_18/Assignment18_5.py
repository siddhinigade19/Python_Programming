"""program which accept N nos from user and store in list. Return addition of prime nos from list. main file accepts n nos from user and 
pass each no to ChkPrime() function which is part of user and defined module named as MarvellousNum. Name of the function from main file 
should be ListPrime()

Input : 11
Input Elements : 13 5   45  7   4   56  10  34  2   5   8
Output : 54(13+5+7+2+5)    """

def ChkPrime(No):
    if No < 2:
        return False


    for i in range(2, No):
        if No % i == 0:
            return False

    return True