#lista 2 zadanie 2

#liczy na jakim miejscu znajduje sie dana litera
def pozycja(a=input("slowo "),b=input("litera ")):
    for i in range (len(a)):
        if(a[i]==b):
            return f"litera {b} znajduje sie na {i+1} miejscu"

    return f"brak litery {b}"


print(pozycja())