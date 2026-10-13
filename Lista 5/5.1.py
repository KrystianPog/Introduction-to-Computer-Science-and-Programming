# lista 5 zadanie 1

def RGB_na_HTML(kolor):
    liczby="0123456789abcdef"
    a="#"
    for n in kolor:
        x=int(n/16)
        y=n%16
        x=liczby[x]
        y=liczby[y]
        a=a+x+y
    return a


print(RGB_na_HTML(map(int,input("podaj tryplet RGB ").split())))
 
