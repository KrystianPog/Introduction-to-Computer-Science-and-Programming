#lista 5 zadanie 7

#porównuje dwa słowa są anagramami
def anagram(a,b,n=0):
    a=a.lower()
    b=b.lower()
    znaki="!@#$%^&*()_+=-[]{};:,.<>/?"
    for j in znaki:
        a=a.replace(j,"")
        b=b.replace(j,"")
    if (len(a)==0 or len(b)==0):
        return False
    elif (len(a)==len(b)):
            for i in range(len(a)):
                for j in range (len(b)):
                    if(a[i]==b[j]):
                        n=n+1
                        a=a.replace(a[i]," ",1)
                        b=b.replace(b[j],"#",1)
    if (len(a)==n):
        return True
    else:
        return False


print(anagram(input("słowo1 "),input("słowo2 ")))