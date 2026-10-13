#lista 6 zadanie 1 2 3 4

import random as rn
import math as m

def dyski(a,b,r,n):
    """funkcja zwraca liste współrzędnych dysków
       a-dolna granica współrzędnych
       b-górna granica współrzędnych
       r-promień dysków
       n-liczba dysków"""
    map(float,(a,b,r,n))
    lista=[]
    for i in range(n):
        x=rn.uniform(a+r,b-r)
        y=rn.uniform(a+r,b-r)
        lista.append(list((x,y)))
    lista.sort()
    return lista


def kolizja(dysk1,dysk2,r):
    """sprawdza czy dwa dyski na siebie zachodzą i zwraca True jeśli tak, False jeśli nie
       dysk1-współrzędne pierwszego dysku
       dysk2-współrzędne drugiego dysku
       r-promień dysków"""
    x=dysk1[0]-dysk2[0]
    y=dysk1[1]-dysk2[1]
    d=m.sqrt(x**2+y**2)
    if(d<2*r):
        return True
    else:
        return False


def vector(dysk1,dysk2,r):
    """odbija od siebie dyski zachodzące na siebie aby się stykały i zwraca nowe współrzędne
       dysk1-współrzędne pierwszego dysku
       dysk2-współrzędne drugiego dysku
       r-promień dysków"""
    x1,y1=dysk1[0],dysk1[1]
    x2,y2=dysk2[0],dysk2[1]
    d=m.sqrt((x1-x2)**2+(y1-y2)**2)
    x=(x1+x2)/2
    y=(y1+y2)/2
    k=2*r/d
    dysk1[0]=(k*(x1-x))+x
    dysk1[1]=(k*(y1-y))+y
    dysk2[0]=(k*(x2-x))+x
    dysk2[1]=(k*(y2-y))+y
    return [dysk1,dysk2]


def sciana(dysk,a,b,r):
    """sprawdza czy dysk wychodzi poza zadany obszar i zwraca nowe współrzędne dysku
       dysk-współrzędne dysku
       a-dolna granica współrzędnych
       b-górna granica współrzędnych
       r-promień dysku"""
    for i in dysk:
        if(i>b-r):
            dysk[dysk.index(i)]=b-r
        if(i<a+r):
            dysk[dysk.index(i)]=a+r
    return dysk
