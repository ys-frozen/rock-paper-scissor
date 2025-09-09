import random
game=["""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""",
"""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""",
"""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""]
d=int(input("enter your choice(0=rock,1=paper,2=scissor)\n"))
print("your choice:",game[d])
i=random.randint(0,2)
print("computer choice:",i,game[i])

if(d==0 and i==1):
    print("you lose")
elif(d==0 and i==2):
    print("you win")
elif(d==1 and i==0):
    print("you win")
elif(d==1 and i==2):
    print("you lose")
elif(d==2 and i==0):
    print("you lose")
elif(d==2 and i==1):
    print("you win")
else:
    print("TIE")