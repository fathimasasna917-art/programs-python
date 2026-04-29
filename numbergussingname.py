
import random
num=int(input("Guess a number between 1 and 20"))
generated_num= random.randint(1,20)
c=True
while c:
    if(num==generated_num):
        print("you successfully predicted")
        break;
    if (num<generated_num):
        print("you are pradicted too low")

    if(num>generated_num):
        print("you are predicted too high")
    num=int(input("guess a number between 1 and 20"))
