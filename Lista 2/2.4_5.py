#lista 2 zadanie 4,5

a=input("slowo ")
b=input("litera ")

#liczy ile razy dana litera występuje w słowie 
def ile(a,b,n=0):
    for i in range (len(a)):
        if(a[i]==b):
            n=n+1
    if(n==0):
        return "brak litery "+str(b)
    if(n==1):
        return "litera "+str(b)+" wystepuje 1 raz"
    else:
        return "litera "+str(b)+" wystepuje "+str(n)+" razy"


print(ile(a,b))



import time

timer1=time.time()
for i in range(10**6):
    ile(a,b)
y=time.time()-timer1

timer2=time.time()
for i in range(10**6):
    a.count(b)
x=time.time()-timer2

print(x-y)
