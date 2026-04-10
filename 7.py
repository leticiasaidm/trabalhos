#leia um valor e verifique: se é maior que 10 -> "maior que 10"; caso contrario -> "menor ou igual a 10"
a = int(input("digite um numero"))
if a > 10:
    print(f'{a} é maior que 10')
elif a == 10: 
    print(f'{a} é igual a 10')
else:
    print(f'{a} é menor que 10')
    