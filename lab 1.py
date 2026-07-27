# Q1 Check Even or Odd (Python)
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# Q2 Print "Welcome to Python world"
print("Welcome to Python world")

# Q3 Convert KM to Miles and Miles to KM
print("1.KM to Miles")
print("2.Miles to KM")
ch=int(input("Enter choice:"))
if ch==1:
    km=float(input("Enter kilometers:"))
    print("Miles =",km*0.621371)

elif choice==2:
    miles=float(input("Enter miles:"))
    print("Kilometers=",miles/0.621371)

else:
    print("Invalid Choice")

# Q4 Swap Two Numbers Without Third Variable
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
a=a+b
b=a-b
a=a-b
print("After swapping:")
print("a =", a)
print("b =", b)

#Area of Circle, Rectangle and Square
import math
print("1. Circle")
print("2. Rectangle")
print("3. Square")

choice=int(input("Enter choice: "))

if choice==1:
    r=float(input("Radius: "))
    print("Area =", math.pi * r * r)

elif choice == 2:
    l = float(input("Length:"))
    b = float(input("Breadth:"))
    print("Area =",l*b)

elif choice == 3:
    s = float(input("Side:"))
    print("Area =", s * s)

else:
    print("Invalid Choice")

#Simple Interest and Compound Interest
p = float(input("Principal: "))
r = float(input("Rate (%): "))
t = float(input("Time (years): "))

si = (p * r * t) / 100
ci = p * ((1 + r / 100) ** t) - p

print("Simple Interest =", si)
print("Compound Interest =", ci)

#Nature of Roots of Quadratic Equation
import math

a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

d = b * b - 4 * a * c

if d > 0:
    print("Real and Distinct Roots")
    r1 = (-b + math.sqrt(d)) / (2 * a)
    r2 = (-b - math.sqrt(d)) / (2 * a)
    print(r1, r2)

elif d == 0:
    print("Real and Equal Roots")
    r = -b / (2 * a)
    print(r)

else:
    print("Imaginary Roots")

#8(a). Grade using if-else
marks = int(input("Enter marks: "))

if marks > 80:
    print("Grade A")
elif marks >= 61:
    print("Grade B")
elif marks >= 51:
    print("Grade C")
elif marks >= 41:
    print("Grade D")
elif marks >= 35:
    print("Grade E")
else:
    print("Grade F")

#8(b). Grade using match-case (Python 3.10+)
marks = int(input("Enter marks: "))

match marks // 10:
    case 10 | 9 | 8:
        print("Grade A")
    case 7 | 6:
        print("Grade B")
    case 5:
        if marks >= 51:
            print("Grade C")
        else:
            print("Grade D")
    case 4:
        if marks >= 41:
            print("Grade D")
        else:
            print("Grade E")
    case 3:
        if marks >= 35:
            print("Grade E")
        else:
            print("Grade F")
    case _:
        print("Grade F")

#9. Fahrenheit to Celsius
fahrenheit = float(input("Enter temperature in Fahrenheit: "))

celsius = (fahrenheit - 32) * 5 / 9

print("Temperature in Celsius =", round(celsius, 2), "°C")

#10. Convert Days into Years, Months and Days
days = int(input("Enter total days: "))

years = days // 365
days = days % 365

months = days // 30
days = days % 30

print("Years =", years)
print("Months =", months)
print("Days =", days)

#11. Convert Seconds into Hours, Minutes and Seconds
seconds = int(input("Enter seconds: "))

hours = seconds // 3600
seconds %= 3600

minutes = seconds // 60
seconds %= 60

print("Hours =", hours)
print("Minutes =", minutes)
print("Seconds =", seconds)

#12. Check Type of Triangle
a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))

if a == b == c:
    print("Equilateral Triangle")
elif a == b or b == c or a == c:
    print("Isosceles Triangle")
else:
    print("Scalene Triangle")

#13. Largest and Smallest of Four Numbers
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
d = float(input("Enter fourth number: "))

largest = max(a, b, c, d)
smallest = min(a, b, c, d)

print("Largest =", largest)
print("Smallest =", smallest)