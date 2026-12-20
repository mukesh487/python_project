import random

correct=random.randint(1,30)
guess=int(input("Enter a number between 1 to 30:"))



while True:
  if guess<1 and guess >30:
    count=count+1
    print("plese enter a number between 1 to 30")
    guess=int(input("Enter a number between 1 to 30:"))
  if count>=5:
    print("limit is over")
    break

  else:
    if guess>correct:
      count=count+1
      print("to high",count)

      guess=int(input("Enter a number between 1 to 30:"))

    elif guess <correct:
      count=count+1
      print("too low",count)

      guess=int(input("Enter a number between 1 to 30:"))

    else:
      print("print correct")
      count=count+1
      print("number of guess",count)
      break

