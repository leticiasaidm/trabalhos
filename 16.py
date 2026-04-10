#leia um valor e: mostre o tipo; se for numero (apos conversao)->mostre o quadrado
a = int(input("digite um valor"))
print("tipo original:", type(a))
if a == float(a):
    print("tipo convertido:", type(a))
    print(a ** 2)
else:
    print("náo é um valor numérico")



