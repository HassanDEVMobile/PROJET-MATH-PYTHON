
from decimal import Decimal
m = 0
n = 1
print("BIENVENUE DANS PROJET DE DEMONSTRATION DE LA DENSITE DE Q DANS IR")
x = (input("Veuillez saisir le nombre reel x :"))
y = (input("Veuillez saisir le nombre reel y :"))
while y <= x:
        print("Erreur de saisie y doit etre strictement superieur a x")
        y = (input("Veuillez saisir le nombre reel y :"))
Result = Decimal(y)-Decimal(x)
print(Result)
det = Result*n
while det<=1 :
       n = n+1
print(n)
nx = n*x
while (nx > m) :
        m = m+1
print(m)
print(m/n)