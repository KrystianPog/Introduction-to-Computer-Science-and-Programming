# lista 5 zadanie 2

def HTML_na_RGB(kolor):
    lista=[]
    liczby="0123456789abcdef"
    for i in range(1,len(kolor),2):
        x=kolor[i]
        y=kolor[i+1]
        for n in range(len(liczby)):
            if(x==liczby[n]):
                x=n*16
            if(y==liczby[n]):
                y=n
        lista.append(x+y)
    return f"({lista[0]},{lista[1]},{lista[2]})"
            
    

print(HTML_na_RGB(input("podaj kolor w formacie HTML ")))
