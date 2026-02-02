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
        break
        #exit()
print("Failure")
print("")




myString = "Hello, my name is "

name = str(input("what is your name: "))

newString = myString + name

print(newString + " " + name)

print("")





x = 3.1415926535897932382

print("The value of pi is {:.2f}".format(x))

y = 2.71828
z = 1.41421

print("the valuesof pi, e, and sqrt(2) are {:.2f}, {:.2f}, and {:.2f}" .format(x,y,z))

s = "the valuesof pi, e, and sqrt(2) are {:.2f}, {:.2f}, and {:.2f}"

print(s.format(x,y,z))

s1 = "The value of pi is"
s2 = "3.1415926535897932382"

print(s1 + s2)