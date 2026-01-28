import random

num = random.randint(1, 100)
print("Try and guess the number")
for i in range(10):
    print("Guess #", 10-i)
    #print(num)
    a = int(input("Guess a number "))
    if a < num:
        print("Too Low!")
    elif a > num:
        print("Too High")
    else:
        print("Correct!")
        exit()
print("Failure")
