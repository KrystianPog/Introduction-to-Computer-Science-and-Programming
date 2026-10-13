#lista 5 zadanie 3,4

import time

#zlicza czas programów
def timer(nazwa,funkcja):
    start=time.time()
    funkcja(35)
    koniec=(time.time()-start)
    return (f"{nazwa}: {koniec} sekund")

#wypisuje kolejne liczby ciągu fibonacciego rekurencyjnie
def fibonacci1(n):
    n=int(n)
    lista=[]
    def liczby(i):
        if i==1 or i==2:
            return 1
        else:
            return liczby(i-1)+liczby(i-2)
    for j in range (1,n+1):
        lista.append(liczby(j))

    return lista
    
print((fibonacci1(input("ile liczb "))))

#wypisuje kolejne liczby ciągu fibonacciego iteracyjnie
def fibonacci2(n,a=1,b=1):
    lista=[]
    for i in range (int(n)):
        lista.append(a)
        a,b=b,a+b
    return lista
        
print(fibonacci2(input("ile liczb ")))


print(timer("rekurencja",fibonacci1))
print(timer("iteracja",fibonacci2))
