####this project invloves the use of random module which involves finding out a random number guessing game using python code####
import random
def game():
    print("welcome to a guessing!!")
    print("thinking of a number in between 1 to 100")
    a=random.randint(1,100)
    at=0
    max_att=10
    while at<max_att:
        try:
            guess=int(input("enter your guess"))
        except ValueError:
            print("invalid input,enternumber between 1 to 100 only")
            continue
        if guess<1 or guess>100:
            print("please enter in between 1 to 100")
            continue
        at+=1
        if guess<a:
            print("lower number guess above it")
        elif guess>a:
            print("too high guess below it")
        else:
            print("number foundd!!")

            return

if __name__=="__main__":
    game()
