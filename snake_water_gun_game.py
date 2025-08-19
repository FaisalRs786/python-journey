#craete  snake water gun game, the gun beats the snake, the water beats the gun, and the snake beats the water

#                 s w g
# computer =     -1 0 1
# player = s -1   D W L
#          w  0   L D W
#          g  1   W L D
print("WELLCOME TO SNAKE WATER GUN GAME \n")
import random
computer = random.randint(-1 , 2)

print("ENTER -1 FOR SNAKE \nENTER 0 FOR WATER \nENTER 1 FOR GUN \n")
user = int(input("enter your choice "))

def calculate(computer_choice, user_choice):
    if computer_choice == user_choice:
        return 0
    elif computer_choice == -1 and user_choice == 0:
        return -1
    elif computer_choice == 0 and user_choice == 1:
        return -1
    elif computer_choice == 1 and user_choice == -1:
        return -1
    else:
        return 1

score = calculate(computer , user)

match score:
    case 0:
        print(f"computer is {computer} and you are {user} ")
        print("MATCH DRAW")
    case 1:
        print(f"computer is {computer} and you are {user} ")
        print("YOU WIN")
    case -1:
        print(f"computer is {computer} and you are {user} ")
        print("YOU LOOSE")