# Task 1
yas = int(input("Yasinizi daxil edin: "))

if yas >= 18:
    print("Siz ses vere bilersiniz!")
else:
    print("Ses vermek ucun hele cox gencsiniz!")


#Task 2
en = float(input("Duzbucaqlinin enini daxil edin: "))
uzunluq = float(input("Duzbucaqlinin uzunlugunu daxil edin: "))

sahe = en * uzunluq

print(f"Duzbucaqlinin sahesi: {sahe}-dir")

# Task 3
for i in range(1,11):
    print(i, end=" ")


#Task 4
limit = int(input("Bir limit daxil edin: "))
cem = 0

for i in range(1,limit):
    if i % 2 == 0:
        cem += i

print(cem)

# Task 5
sifre = "salam123"

while True:
    daxiledin = input("Zehmet olmasa, sifreni daxil edin: ")
    if daxiledin.lower() == sifre.lower():
        print("Daxil olundu!")
        break
    else:
        print("Sifre yalnis oldu, yeniden deneyin!\n")

# Task 6
import random 

reqem = random.randint(0,100)

print(reqem)

cehd = 3

while cehd > 0:
    texmin = int(input("Reqem daxil edin: "))
    if texmin > reqem:
        print("Biraz daha kicik texmin edin!")
        cehd -= 1

        print(f"Cehd sayi {cehd}")
    elif texmin < reqem:
        print("Biraz daha boyuk texmin edin!")
        cehd -= 1
        print(f"Cehd sayi {cehd}")
    
    else:
        print("Siz duzgun tapdiniz")
        break




