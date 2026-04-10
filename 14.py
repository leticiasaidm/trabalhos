#leia um valor e: converta para inteiro; se for multiplo de 3 -> "multiplo de 3"; senao -> "nao é multiplo"
a = int(input("digite um numero"))
print(type(a == int))
if a % 3 == 0:
    print("multiplo de 3")
else:
    print("nao é multiplo de 3")
    