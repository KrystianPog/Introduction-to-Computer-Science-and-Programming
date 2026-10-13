#lista 2 zadanie 6

a=input("slowo1 ")
b=input("slowo2 ")

#porównuje dwa słowa czy są takie same
def porownywanie(a,b,n=0,m=[]):
    n=min(len(a),len(b))
    for i in range (n):
        m.append(a[i]==b[i])
    n=abs(len(a)-len(b))
    for i in range (n):
         m.append(False)
         
    return m

print(porownywanie(a,b))
