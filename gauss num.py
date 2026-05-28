print("hello yug !!")
import random

random_num=random.randint(1,50)
print("gauss the number between (1-50) ")
print ("you have three chances!  ")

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
print("hello game")
print"hello"
