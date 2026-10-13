# lista 3 zadanie 6

from math import comb

n=int(input("ile wierszy "))

#funkcja która robi liste kolejnych wierszy trójkąta Pascala                 
def pascal(n,lista_list=[],lista=[]):
    for i in range (n):
        lista=[]
        for j in range (i+1):
            lista.append(comb(i,j))
        lista_list.append(lista)

    return lista_list
        

for i in range (n): #sprawia że ładnie wygląda
    a=str(pascal(n)[n-1])
    a=a.replace("[","")
    a=a.replace("]","")
    a=a.replace(",","")
    b=len(a)
    a=str(pascal(n)[i])
    a=a.replace("[","")
    a=a.replace("]","")
    a=a.replace(",","")
    print(a.center(b))
