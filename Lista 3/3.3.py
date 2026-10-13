# lista 3 zadanie 3

# szyfruje tekst szyfrem ROT13
def ROT13(a=input("podaj tekst do zaszyfrowania ")):
    lista1="abcdefghijklmnopqrstuvwxyz"
    lista2="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for i in range (len(a)):
        b=a
        for j in range (len(lista1)):
            if (a[i]==lista1[j]):
                b=a[:i]+lista1[(j+13)%26]+a[i+1:]
            elif (a[i]==lista2[j]):
                b=a[:i]+lista2[(j+13)%26]+a[i+1:]
        a=b
        
    return b


print(ROT13())
