#write  ascript that checks if someone is eligible to vote

age=int(input(" enter age:"))

if age >= 18:
  print("you are eligible to vote")
else: 
  print("you are not viable to vote. under age.......")


  #write a script that checks if a number is odd or even 

number=int(input(" enter number:"))

if number % 2 ==0:
  print(f"{number} is even numer")
else:
  print(f"{number}  is odd number")

# write a script  that check ("python123") is valid
# else wrong password

password=(input("enter password")).strip()

if password == "python123":
  print(f"{password} is valid")
else:
  print(f"{password} is wrong  ") 

# Write a Python script that:

# 1 :Asks the user to enter their score (0-100)
# 2 :Prints their grade based on this:

# 90 and above  → "A - Excellent!"
# 80 to 89      → "B - Good job!"
# 70 to 79      → "C - Average"
# 60 to 69      → "D - Below average"
# below 60      → "F - Failed"

score = int(input("enter your score: "))

if score >= 90:
    print("A - Excellent!")
elif score >= 80:
    print("B - Good job!")
elif score >= 70:
    print("C - Average")
elif score >= 60:
    print("D - Below average")
else:
    print("F - Failed")

    # wirte a  script that checks the largest of three numbers

num1=int(input("enter the first number:"))
num2=int(input("enter the second  number:"))
num3=int(input("enter the third  number:"))
    
if num1 > num2 and num1>num3:
       print(f"{num1}is the largest number")

elif num2>num1 and num2>num3:
       print(f"{num2} is the largest number ") 
elif num3>num1 and num3>num2:
       print(f"{num2} is the larget number ")      

else: 
       print("they are equal")   

  