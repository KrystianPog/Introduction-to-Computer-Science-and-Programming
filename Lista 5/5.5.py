#lista 5 zadanie 5

def palindrom(a):
    znaki="!@#$%^&*()_+=-[]{};:,.<>/? "
    for n in znaki:
        a = a.replace(n,"")
    a = a.lower()
    if (len(a)==0):
        return False
    else:
        for i in range(len(a)):
            if(a[i]!=a[-i-1]):
                return False
    return True


print(palindrom(input("słowo ")))