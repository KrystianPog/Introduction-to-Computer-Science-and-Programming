# lista 4 zadanie 1

# Błąd pojawia się ponieważ python nie ma dokładnej reprezentacji niektórych liczb po przecinku

#wypisuje liczby dla których pojawia się bład
def error(a):
    lista=[]
    for i in range (a):
        n=i/100*100-i
        if (n!=0):
            lista.append(i)
    if (lista==[]):
        return None

    return lista

print(error(int(input("podaj zakres "))))
    
