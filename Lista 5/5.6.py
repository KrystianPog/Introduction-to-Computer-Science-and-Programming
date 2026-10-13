# lista 5 zadanie 6

#sprawdza czy lista jest posortowana
def czy_posortowane(lista):
    if lista==[]:
        return "pusta lista!"
    
    litery="AaBbCcDdEeFfGgHhIiJjKkLlMmNnOoPpQqRrSsTtUuVvWwXxYyZz"
        
    #zamienia litery na liczby równe pozycji w alfabecie, a do liczb dodaje 56
    for i in range(len(lista)):
        try:
            a=int(lista[i])
            lista.remove(lista[i])
            lista.insert(i,a+56)
        except:
            for j in range(len(litery)):
                if (lista[i]==litery[j]):
                    lista.remove(lista[i])
                    lista.insert(i,j)
                  
    #sprawdza czy liczby są posortowane            
    for i in range(len(lista)):
        for j in range(len(lista)):
            if(i<j):
                if(lista[i]>lista[j]):
                    return False
    return True

                        


    
print(czy_posortowane(list(input("podaj liste ").split())))
