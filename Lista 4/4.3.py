# lista 4 zadanie 3

import math

x=9.8**201
y=10.2**199

#sprawdzamy dla jakiego wzoru nie działa
try:
    print(y*math.sqrt((x/y)**2+1))
except OverflowError as err:
    print("Nie działa dla y*sqrt(x/y+1)",err)
    
try:
    print(math.sqrt(x**2+y**2)) #nie działa bo przekracza zakres 
except OverflowError as err:
    print("Nie działa dla sqrt(x**2+y**2)",err)
