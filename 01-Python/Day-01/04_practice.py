#Find the largest of three numbers without using max().
a=10
b=8
c=45

if a>b and a>c:
    print("Largest number is:",a)
elif b>a and b>c:
    print("Largest number is:",b)
else:
    print("Largest number is:",c)

#Check whether a year is a leap year.

year=int(input("Enter a year:"))
if (year%4==0 and year%100!=0) or (year%400==0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year") 

#Convert Celsius to Fahrenheit
celsius=float(input("Enter the temperature in Celsius: "))
fahrenheit=(celsius*9/5)+32
print(f"The temperature in Fahrenheit is: {fahrenheit}")

#Check whether a number is divisible by both 5 and 11
number=int(input("Enter the number:"))
if(number%5==0 and number%11==0):
    print("The number is divisible by both 5 and 11")
else:
    print("The number is not divisible by both 5 and 11")

#Create a calculator using if-elif-else
num1=float(input("Enter first number:"))
operator=input("Enter the operator(+,-,*,/) only: ")
num2=float(input("Enter second number:"))

if operator=="+":
    print(f"The result of{num1} and {num2} is:{num1+num2}")
elif operator =="-":
    print(f"The result of {num1} and {num2} is {num1-num2}")
elif operator=="*":
    print(f"The result of {num1} and {num2} is {num1*num2}")
elif operator=="/": 
    if num2!=0:
        print(f"The result of {num1} and {num2} is {num1/num2}")
    else:
        print("Division by zero is not allowed")
else:
    print("Invalid operator. Please use +, -, *, or / only.")