name=input("Enter the name: ")

m1=int(input("Enter the marks of subject 1: "))
m2=int(input("Enter the marks of subject 2: "))
m3=int(input("Enter the marks of subject 3: "))
m4=int(input("Enter the marks of subject 4: "))

total=m1+m2+m3+m4
percentage=(total/400)*100

print("\n-----------Student Marks Report-----------")
print("Name:",name)
print("Total marks:",total)
print("Percentage:",percentage,"%")

if percentage >= 90:
    print("Grade: A")

elif percentage >= 75:
    print("Grade: B")

elif percentage >= 60:
    print("Grade: C")

elif percentage >= 40:
    print("Grade: D")

else:
    print("Grade: Fail")