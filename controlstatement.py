# check whether number is odd or even
number=int(input("enter a number"))
if number % 2 == 0:
    print(f"{number} is an even number")
else:
    print(f"{number}is an odd number")
# craete a script that checks the largest number of the three
num1=int(input("enter first number"))
num2=int(input("enter second number"))
num3=int(input("enter third number"))
if num3 > num2 and num3 > num1:
     print(f"{num3} > {num2} and {num3}")
elif num2 > num1 and num2 > num3:
     print(f"{num2} > {num3} and {num1}")
elif num3 > num1 and num3 > num2:
     print(f"{num3} > {num1} and {num2}")
else:
    print(f"They are the same values")