a=int(input("brinchi sonni kriting:"))
b=int(input("ikkinchi son kriting:"))
if a >b:
    print("birinchi son katta")
elif a<b:
    print("ikkinchi son katta")





klass=int(input("Yoshingizni kriting"))
if klass >= 18:
    print("Balogat yoshiga yetgansiz")
elif klass<= 18:
    print("Balog'at yoshiga yetmagansiz")




klass1=int(input("Birinchi sonni kriting"))
klass2=int(input("ikkinchi sonni kriting"))
if klass1 >0:
    print("True")
elif klass2<=0:
    print("False")




ism=input("Ismingizni kiriting: ")
yosh=int(input("Yoshingizni kiriting: "))
if ism == "Ali" and yosh>18:
    print("Xush kelibsiz Ali")
else:
    print("Kechirasiz bunday nomli odam topilmadi ")




son=int(input("1- son kiriting: "))
son1=int(input("2- soni kirting: "))
son2=int(input("3- soni kiriting: "))
natija=son+son1+son2/3
print("Uchta soni o\'rtacha qiymat" ,natija)