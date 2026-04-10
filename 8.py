#leia um numero e: se for positivo, mostre a raiz aproximada (use **0.5); caso contrario, informe "numero invalido"
a = int(input("digite um numero"))
if a > 0:
    print(a ** 0.5)
    print("positivo")
else:
    print("numero invalido")
