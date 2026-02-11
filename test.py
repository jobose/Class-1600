import random
import math

#1____________________________________

base = 3
height = 5
area1 = 0.5*base*height
print("1. {:.2f}".format(area1))

#2____________________________________
s1 = 4
s2 = 3
angle = 95
angle = (angle * math.pi)/180
area = 0.5*s1*s2*math.sin(angle)
print("2 {:.2f}".format(area))

#3___________________________________
rs1 = 3
rs2 = 5
rarea = rs1*rs2 
print("3. {:.2f}".format(rarea))

#4___________________________________
ss1 = 3
sarea = ss1*ss1 
print("4. {:.2f}".format(sarea))

'''
def perimeterOfRectangle(length:float, width:float) -> float:
    perimeter = 2 * (length + width)
    return perimeter

def areaOfRectangle(length:float, width:float) -> float:
    area = length * width
    return area

rectangleLength: float = -1.0
rectangleWidth: float = -1.0

while rectangleLength <= 0:
    rectangleLength = float(input("Enter in the length of the rectangle: "))

while rectangleWidth <= 0:
    rectangleWidth = float(input("Enter in the width of the rectangle: "))

perimeterRectangle = perimeterOfRectangle(rectangleLength, rectangleWidth)
areaRectangle = areaOfRectangle(rectangleLength, rectangleWidth)
print("The perimeter of the rectangle is: {:.2f}".format(perimeterRectangle))
print("The area of the rectangle is: {:.2f}".format(areaRectangle))

def areaOfTriangle(base:float, height:float):
    area = 0.5*base*height
    return area
    '''
'''
    Compute the area of a triangle given the bnase and the height
    
    parameters 
    -----------------
    Base:float 
        Base of the triangle
    Height:float
        Height of the triangle

    returns
    ---------------
    area:float 
        Area of triangle
    
    '''
'''
#Call the funtion - note that we are outside of the function thanks to indentation
triangleBase = float(input("Enter in the Base of the triangle: "))
trianlgeHeight = float(input("Enter in the height of the triangle: "))
areaTriangle = areaOfTriangle(triangleBase, trianlgeHeight)

print("The area of the triangle is: ", areaTriangle)
'''
'''n = 10
i=1
sum = 0 

while i <= n:
    sum += i
    i+=1
print("The sum is", sum)

pi = 3.141592653589
new = int(pi)
print(new, ".")
while pi > 0.0001:
    pi = pi - new
    pi = pi*10
    new = int(pi)
    print(new)
'''

'''
firstNum = 0
SecondNum = 0
thirdNum = 0

if firstNum > SecondNum and firstNum > thirdNum:
    print("The first number {:d} is greater than the second number {:d} and the thrid number {:d}. \n".format(firstNum,SecondNum, thirdNum))
elif SecondNum > firstNum and SecondNum > thirdNum: 
    print("The second number {:d} is greater than the first number {:d} and the thrid number {:d}. \n".format(firstNum,SecondNum, thirdNum))
elif thirdNum > firstNum and thirdNum > SecondNum:
    print("The third number {:d} is greater than the first number {:d} and the second number {:d}. \n".format(firstNum,SecondNum, thirdNum))
else:
    print("The first number {:d} and the second number {:d} and the third number {:d} are equal to each other. \n" .format(firstNum,SecondNum, thirdNum))
'''
    


'''
a = True
b = False

print("A is", a)
print("The type of B is: ", type(b))

x = 4
y = 5

print("The X > Y is ", x>y) an


firstNum = "a"
SecondNum = 0
if not(isinstance(firstNum,str)) and not(isinstance(SecondNum, str)):
    if firstNum > SecondNum:
        print("The first number {:d} is greater than the second number {:d}. \n".format(firstNum,SecondNum))
    elif firstNum < SecondNum: 
        print("The first number {:d} is less than the second number {:d}. \n".format(firstNum,SecondNum))
    else: 
        print("The first number {:d} and the second number {:d} are equal to each other. \n" .format(firstNum,SecondNum))
else:
    print("One of the numbers contains a charater that is not a number. Please fix before running agian.\n")
'''

#Guess the number
'''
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
'''

#testing if strings can combine
'''
myString = "Hello, my name is "

name = str(input("what is your name: "))

newString = myString + name

print(newString + " " + name)

print("")
'''


#How to properly print in Python
'''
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
'''