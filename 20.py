#leia um valor e: verifique se ele está entre 0 e 100, caso o numero esteja fora do intervalo, mostre na tela o valor
a = int(input("digite um valor"))
if 0 <= a <= 100:
    print("dentro do intervalo")
else:
    print(f'{a}')
    