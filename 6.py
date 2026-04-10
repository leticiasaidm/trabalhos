#leia dois numeros e exiba qual é o maior 
a = int(input("digite o primeiro numero"))
b = int(input("digite o segundo numero"))
if a > b:
    print(f'{a} é o maior numero')
elif a == b:
    print(f'{a} e {b} são iguais')
else:
    print(f'{b} é o maior numero')