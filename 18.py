#leia um numero e: mostre se ele é par positivo, par negativo, impar positivo, impar negativo ou neutro
a = int(input("digite um numero"))
if 0 < a:
    print(a % 2 == 0)
    print("par positivo")
elif 0 > a:
    print(a % 2 == 0)
    print("par negativo")
if 0 < a:
    print(a % 2 != 0)
    print("impar positivo")
elif 0 > a:
    print(a % 2 != 0)
    print("impar negativo")
else: 
    print("neutro")
