#lista 2 zadanie 3

#znajduje na jakim miejscu jest dana litera od pewnego miejsca
def pozycja(a=input("slowo "),b=input("litera "),c=int(input("od jakiego momentu "))):
    for i in range (c-1,len(a)):
        if(a[i]==b):
            return(f"litera {b} znajduje sie na {i+1} miejscu")

    return(f"brak litery {b}")


print(pozycja())
