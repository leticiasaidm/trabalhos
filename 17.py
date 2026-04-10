#leia idade e:mostre: menor de idade (<18); adulto (18 a 59); idoso (60+)
a = int(input("digite a sua idade"))
if a < 18:
    print("menor de idade")
elif 18 <= a <= 59:
    print("adulto")
else:
    print("idoso")
