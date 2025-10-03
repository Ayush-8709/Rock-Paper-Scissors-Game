rock="""
    ROCK
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""
paper="""
    PAPER
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)

"""
scissors="""
    SCISSORS
     _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)

"""
image=[rock,paper,scissors]    
user_choice=int(input("Enter 0 for ROCK , 1 for PAPER , 2 for SCISSORs: "))
if user_choice>=3 or user_choice<0:
    print("You enter a invaild number")
else:
     print(f"YOU CHOOSE {image[user_choice]}")                       
     import random
     computer_choice=random.randint(0,2)
     print(f"COMPUTER CHOOSE {image[computer_choice]}")
     if user_choice==computer_choice:   
        print("Match is draw")
     elif user_choice==0 and computer_choice==2:
        print("You win")
     elif user_choice==2 and computer_choice==0:
        print("You lose")
     elif user_choice>computer_choice:
        print("You win")
     elif user_choice<computer_choice:
        print("You lose")
