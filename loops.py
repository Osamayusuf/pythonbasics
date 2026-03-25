# while loops

num=5

while num<=15:

  print(num)

  num+=1

  # create a script starting with a 50

  num2=50

  while num2>=0:

    print(num2)

    num2-=5


secret=7
guess=0

while guess!=secret:
  guess=int(input("enter the number"))
  if guess == secret:
   print("correct")
  else :
    print("try again")


# for loops
    cars=["mercedes","volvo","Bmw","mazda","subaru"]
    for i in cars:
      print(i)