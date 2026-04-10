#leia dois numeros e: mostre a soma; mostre qual é maior ou se são iguais
a = int(input("digite o primeiro numero"))
b = int(input("digite o segundo numero"))
soma = a + b 
print(soma)
if a > b:
    print(f' {a} é maior')
elif a == b:
    print(f' {a} e {b} são iguais')
else:
    print(f' {b} é maior')
