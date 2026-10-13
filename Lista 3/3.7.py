# lista 3 zadanie 7

import math
print("ax^2+bx+c")
a=float(input("a= "))
b=float(input("b= "))
c=float(input("c= "))

# dla danych a,b,c rozwiązuje trójmian kwadratowy
def f_kwadratowa(a,b,c,d=0,x1=0,x2=0):
    d=(b**2)-(4*a*c)
    if (a==0):
        return "To nie jest funkcja kwadratowa"
    elif(d>=0):
        x1=(-b+math.sqrt(d))/(2*a)
        x2=(-b-math.sqrt(d))/(2*a)
        if (d==0):
            return x1
        else:
            return x1,x2
    else:
        return "brak rozwiązań"


print(f_kwadratowa(a,b,c))
