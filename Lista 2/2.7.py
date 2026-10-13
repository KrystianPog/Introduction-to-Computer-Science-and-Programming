#lista 2 zadanie 7

x=input("ile liczb ")

#wypisuje kolejne liczby ciągu fibonacciego
def fibonacci(x,n=0,a=0,b=0,c=1):
    for i in range (int(x)):
        if(int(x)>n):
            print(c)
            a=b
            b=c
            c=a+b
            n=n+1


fibonacci(x)
