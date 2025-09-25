#Task 1
import datetime
def todaysdate():
    return datetime.date.today()

print(todaysdate())

today = datetime.date.today()
Month= int(input("your birthday month 1-12:"))
Day= int(input("Your birthday date 1-31:"))
Birthday = datetime.date(today.year, Month, Day)

if Birthday < today:
    Birthday = datetime.date(today.year + 1, Month, Day)
print((Birthday-today).days, "days until your birthday")

#Task 2
import math
r = int(input("Input radius:"))
def Area():
    return math.pi* r**2 
print("The Area of the circle is", round (Area(),3))

def circle_circumference():
    return 2* math.pi *r
print("The circle circumference is", round (circle_circumference(),2))