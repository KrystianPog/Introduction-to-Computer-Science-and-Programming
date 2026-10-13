# lista 4 zadanie 2

import matplotlib.pyplot as plt
import numpy as np

#funkcja podająca silnie 
def silnia(a):
    if(a==0):
        return 1
    for i in range (a-1):
        a=(i+1)*a

    return a

#funkcja liczy e do x dla pewnego zakresu szeregu Taylora
def e_do_x(x,N,suma=0):
    for i in range (N+1):
        suma=suma+(x**i)/silnia(i)

    return suma

#rysuje wykres zależności błedu względnego funkcji e_do_x od N
def wykres(x,N):
    plt.xlabel("N")
    plt.ylabel("błąd")
    lista,indeks=[],[]
    for i in range (N+1):
        błąd=abs(e_do_x(x,i)-np.exp(x))/np.exp(x)
        lista.append(błąd)
        indeks.append(i)
        
    plt.title(f"błąd dla x={x} i N={N}")    
    xpoints=np.array(indeks)
    ypoints=np.array(lista)    
    plt.plot(xpoints,ypoints)

    return plt.show()
   
wykres(10,60)
wykres(2,60)
wykres(-2,60)
wykres(-10,60)


