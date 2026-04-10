#leia dois numeros e: verifique se sao iguais ou diferentes. sendo diferentes mostre a diferença entre eles
a = int(input("digite o primeiro numero"))
b = int(input("digite o segundo numero"))
if a == b:
    print(f'{a} e {b} são numeros iguais')
elif a != b:
    print(f'{a} e {b} são numeros diferentes')
    print(f'a diferença é {abs (a - b)}')

    