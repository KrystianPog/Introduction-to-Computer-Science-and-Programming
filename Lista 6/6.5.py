#lista 6 zadanie 5

import matplotlib.pyplot as plt
import moje_funkcje as mf
import copy


def silnik(lista,a,b,r):
    """z podanej listy dysków liczy czy któreś na siebie zachodzą a później je od siebie
       odbija tak żeby się ze sobą stykały oraz sprawdza czy dysk nie wychodzi poza zadany
       obszar i finalnie zwraca liste dysków co najwyżej stykających się ze sobą
       lista-lista współrzędnych dysków
       a-dolna granica współrzędnych
       b-górna granica współrzędnych
       r-promień dysków"""
    lista.sort()
    x=copy.deepcopy(lista)
    for i in lista:
        mf.sciana(i,a,b,r)
        for j in lista:
            if(i!=j):
                if(mf.kolizja(i,j,r)==True):
                    lista[lista.index(i)]=mf.vector(i,j,r)[0]
                    lista[lista.index(j)]=mf.vector(i,j,r)[1]
    if(x!=lista):
        return silnik(lista,a,b,r)
    else:
        return lista


def wykres(a,b,n,r):
    """"""
    lista=mf.dyski(a,b,r,n)
    for i in lista:
        plt.subplot(1,2,1)
        plt.title("Wykres początkowy")
        plt.xticks((a,b))
        plt.yticks((a,b))
        dysk=plt.Circle((i[0],i[1]),r)
        plt.gca().add_patch(dysk)
        plt.grid()
    for i in silnik(lista,a,b,r):
        plt.subplot(1,2,2)
        plt.title("Wykres końcowy")
        plt.xticks((a,b))
        plt.yticks((a,b))
        dysk=plt.Circle((i[0],i[1]),r)
        plt.gca().add_patch(dysk)
        plt.grid()
    plt.show()

    
wykres(-15,15,300,0.5)
