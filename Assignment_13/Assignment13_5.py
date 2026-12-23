# program which accepts marks and display grade
# >=75 -> Distinction  >= 60 -> First class  >= 50 -> Second Class  < 50 -> Fail 

marks = int(input("Enter your marks: "))

if marks >= 75:
    print("Distinction: ",marks)

elif marks >= 60 and marks <= 75:
    print("First Class: ",marks)

elif marks >= 50 and marks <= 60:
    print("Second Class: ",marks)

else:
    print("Fail: ",marks)

