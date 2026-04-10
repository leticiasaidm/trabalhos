#leia um numero e: se for par e positivo -> "par positivo"; se for par e negavito -> "par negativo"; caso contrario -> "Impar"
a = int(input("digite um numero"))
if a % 2 == 0 and a > 0: 
    print("par positivo")
elif a % 2 == 0  and a < 0:
    print("par negativo")
else: 
    print("impar")
