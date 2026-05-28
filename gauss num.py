import random

# options to user
random_num=random.randint(1,50)
print("Gauss the number between (1-50) ")
print ("You have three chances!  ")

# loops
for i in range(3):
    gauss_num =input(f"attempt {i+1} - Enter your gauss: ") 
    gauss = int(gauss_num)

    if gauss == random_num:
        print("YOU WON!! ")
        break
    elif gauss < random_num: # for else method
        print("TOO LOW! , Try higher ")
    else:
        print("TOO HIGH , Try lower ")
else:
    print(f"YOU LOSS , the number is {random_num}")
print("Game Over! ")