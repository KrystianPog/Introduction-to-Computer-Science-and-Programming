# lista 3 zadanie 4

# szyfruje tekst szyfrem ROT13
def ROT13(a):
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


print(ROT13("""'N zna, n cyna, n pnany: Cnanzn!'
N PBQR BS RGUVPNY ORUNIVBE SBE CNGVRAGF:
1. QB ABG RKCRPG LBHE QBPGBE GB FUNER LBHE QVFPBZSBEG. Vaibyirzrag
jvgu gur cngvrag’f fhssrevat zvtug pnhfr uvz gb ybfr inyhnoyr
fpvragvsvp bowrpgvivgl.
2. OR PURRESHY NG NYY GVZRF. Lbhe qbpgbe yrnqf n ohfl naq gelvat
yvsr naq erdhverf nyy gur tragyrarff naq ernffhenapr ur pna trg.
3. GEL GB FHSSRE SEBZ GUR QVFRNFR SBE JUVPU LBH NER ORVAT GERNGRQ.
Erzrzore gung lbhe qbpgbe unf n cebsrffvbany erchgngvba gb
hcubyq."""))
