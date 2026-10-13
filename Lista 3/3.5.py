# lista 3 zadanie 5

#liczy NWD z podanej listy liczb
def NWD(lista=list(map(int,input("podaj liste liczb ").split())),a=0,b=0,c=0,d=0):
    for i in range (len(lista)-1):
        a=lista[0]
        b=lista[1]
        while(min(a,b)!=0):
            c=max(a,b)%min(a,b)
            d=min(a,b)
            a=c
            b=d
        lista.remove(lista[0])
        lista[0]=b
    return b

print (NWD())
