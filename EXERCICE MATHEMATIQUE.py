from decimal import Decimal
import math
m = 0
n = 1
print("AUTEUR :Diabagate Hassan ilias L1 Computer Science G2")
print("BIENVENUE DANS LE PROJET DE DEMONSTRATION DE LA DENSITE DE Q DANS IR")
x = Decimal(input("Veuillez saisir le nombre reel x :"))
y = Decimal(input("Veuillez saisir le nombre reel y :"))
while y <= x:
        print("Erreur de saisie y doit etre strictement superieur a x")
        y = Decimal(input("Veuillez saisir le nombre reel y :"))
Result = y-x
print(Result)
if Result > 0:
    det = Result * n
    while det <= 1:
        n = n + 1
        det = Result * n
    print(n)
    nx = n * x
    if nx > 0:
        print(nx)
        while (m <= nx):
            m = m + 1
        print(m)
        print(str(x) + "<" + str(m / n) + "<" + str(y))
    else :
        m = math.floor(nx)
        print(m)
        m = m + 1
        print(m)
        print(str(x) + "<" + str(m / n) + "<" + str(y))

