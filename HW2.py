import sys

print("Unit conversion utility")
print("-----------------------\n")
print("Choose what conversion you want to perform:\n")
print("1. Meters to miles.")
print("2. Miles to Meters.")
print("3. Watts to Horsepower.")
print("4. Horsepower to Watts.")
print("5. Kilograms to pounds mass.")
print("6.Pounds mass to Kilograms.\n")

meter = 1.0
miles = 1.0
watts = 1.0
horsepower = 1.0
kilo = 1.0
lbs = 1.0

def m2Mile(a:float) -> float:
    b = a * 0.000621371
    return b

def mile2m(a:float) -> float:
    b = a * 1609.34
    return b

def w2Hp(a:float) -> float:
    b = a * 0.00134102
    return b

def hp2w(a:float) -> float:
    b = a * 745.7
    return b

def k2lb(a:float) -> float:
    b = a * 2.20462
    return b

def lb2k(a:float) -> float:
    b = a * 0.453592
    return b

def message(a:str, b:str, c:float, d:float) -> str:
    print("{:.2f} {:str} is equal to {:.2f} {:str}:".format(c,a,d,b))

while 1:
    choice = int(input("Insert a choice [1-6]:"))

    match(choice):
        case 1:
            meters = float(input("Insert the value in meters to be converted into miles:"))
            miles = m2Mile(meters)
            print("{:.2f} meters is equal to {:.2f} miles".format(meter,miles))
            sys.exit(0)
        case 2:
            miles = float(input("Insert the value in miles to be converted into meters:"))
            meter = mile2m(miles)
            print("{:.2f} meters is equal to {:.2f} miles".format(miles,meter))
            sys.exit(0)
        case 3:
            watts = float(input("Insert the value in watts to be converted into horsepower:"))
            horsepower = w2Hp(watts)
            print("{:.2f} watts is equal to {:.2f} horsepower".format(watts,horsepower))
            sys.exit(0)
        case 4:
            horsepower = float(input("Insert the value in horsepower to be converted into watts:"))
            watts = hp2w(horsepower)
            print("{:.2f} horsepower is equal to {:.2f} watts".format(horsepower,watts))
            sys.exit(0)
        case 5:
            kilo = float(input("Insert the value in kilograms to be converted into pounds mass:"))
            lbs = k2lb(kilo)
            print("{:.2f} kilograms is equal to {:.2f} pounds mass".format(kilo,lbs))
            sys.exit(0)
        case 6: 
            lbs = float(input("Insert the value in pounds mass to be converted into kilograms:"))
            kilo = lb2k(lbs)
            print("{:.2f} kilograms is equal to {:.2f} pounds mass".format(lbs, kilo))
            sys.exit(0)
        case _:
            print("Invalid choice. Please, try again.")

