name = input("enter your name:")
age = input("enter your age:")
marks = input("enter your marks:")

if age >='19': 
    category="adult"
else:
    category = "minor"

if marks >= '90':
    grade = "A"
elif marks >= '75':
    grade = "B"
elif marks >= '50':
    grade = "C"
else:
    grade = "Fail"           


output = f"Name: {name}, Category:{category}, Grade: {grade}."


 









print("-----------------------------------")
print(output)
print("-----------------------------------")


string=input("Enter the string")
#number of caracterrs =sum(1 for char in string)
#vowels="aeiouAEIOU"
# number of vowels=sum(1 for char in strings of char in vowels)

#output=f"the number of characters in the string is :(number of chaaracters)and the number of vowels in the string is:(number of vowels)"

integers=("24","56", "43","85","79")
maximuminterges=max(integers)

output=f"the maximum integer is:{maximuminteger} and the sum of the integer is:{summation}"

print("=======================")
print(output)
print("=======================")


