# lista 4 zadanie 4

import numpy as np

#sprawdza dwa wzory i wypisuje błąd jak wynik jest równy 0 
a,c,i=1,1,1
while i<=100:
    b=((10**8.5-10**7.4)/100)*i

    x1=(1/(2*a))*(-b+np.sign(b)*np.sqrt(b**2-4*a*c)) #czasami za małe liczby
    x2=(1/(2*a))*(-b-np.sign(b)*np.sqrt(b**2-4*a*c))
    if (x1==0 or x2==0):
        print(f"błąd dla wzorów 1 i b={b}") #błąd przez utrate cyfr znaczących i zmiane na 0.0
        
    x1=(1/(2*a))*(-b-np.sign(b)*np.sqrt(b**2-4*a*c))
    x2=c/(a*x1)
    if (x1==0 or x2==0):
        print(f"błąd dla wzorów 2 i b={b}")
    i+=1


