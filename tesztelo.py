import random
import time
pontok = 0

fajl = open('loimkerdesek.txt')
nehezseg = []
kerdes = []
A = []
B = []
C = []
D = []
valasz = []
kategoria = []
elsosor = fajl.readline()
elsosor = elsosor.strip()
for sor in fajl:
    sor = sor.strip().split("\t")
    nehezseg.append(int(sor[0]))
    kerdes.append(sor[1])
    A.append(sor[2])
    B.append(sor[3])
    C.append(sor[4])
    D.append(sor[5])
    valasz.append(sor[6])
    kategoria.append(sor[7])
fajl.close()

szint = int(input("Válassz szintet:"))
nev = input("Add meg a neved:")

def kor(nev):
    start_time = time.time()
    kor = random.choice(kerdes)
    index = kerdes.index(kor)
    while nehezseg[index] != szint:
        kor = random.choice(kerdes)
        index = kerdes.index(kor)
    print(kor)
    print(A[index], B[index], C[index], D[index])
    print(valasz[index])
    asd = input("Mi a válasz?")
    if asd.upper() == valasz[index] or asd == valasz[index]:
        print("Helyes válasz továbbjutottál a következő körbe.")
        pontszam(True)
        print()
        nehezseg.remove(nehezseg[index])
        kerdes.remove(kerdes[index])
        A.remove(A[index])
        B.remove(B[index])
        C.remove(C[index])
        D.remove(D[index])
        valasz.remove(valasz[index])
        kategoria.remove(kategoria[index])
        end_time = time.time()
        duration = round(end_time - start_time)
        return True, duration
    else:
        end_time = time.time()
        duration = round(end_time - start_time)
        return False, duration

def pontszam(ertek):
    global pontok
    if ertek == True :
        pontok += 1
def korvege(ertek, duration):
    if ertek == False:
        print("A játéknak vége kiestél. Ennyi pontod lett:", pontok,"A kör", duration, "mp-ig tartott." )
def main():
    ertek = True
    while ertek:
        ertek, duration = kor(nev)
        if not ertek:
            break
    korvege(ertek, duration)
main()