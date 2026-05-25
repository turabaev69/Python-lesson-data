# print("Salom dunyo")

# O'zgaruvchilar

# ism = "bunyod"   # string = text saqlaydigan o'zgaruvchi

# yosh = 30     # integer = butun son saqlaydigan o'zgaruvchi. digit = raqam saqlaydi.

# narx = 15.4   # float = o'nlik son saqlaydigan o'zgaruvchi

# is_talaba = True # boolean = True yoki False qiymat saqlaydigan o'zgaruvchi. True ~ False


# print("Salom dunyo", ism)
# print("Mening yoshim: ", yosh)



# if ism == "ali":
#     print("Salom Ali")
# elif yosh == 26:
#     print("Siz Ali bilan tengdosh ekansiz")
# else:
#     print("Siz Ali emassiz")


### operatorlar. = - == - tenglish belgisi. + - qoshuv belgisi, - ayiruv belgisi, * - ko'paytirish. > - katta, < - kichik, >= - katta yoki teng, <= kichik yoki teng. != teng emas.

# baho = 5

# if baho == 5:
#     print("Zo'r baho, shunaqa o'qing")
# elif baho == 4:
#     print("Yaxshiyu, lekin yaxshiroq o'qing")
# elif baho == 3:
#     print("Bu 2 dan yaxshiyu, lekin o'qish kerak")
# elif baho == 2:
#     print("Nimaga yaxshi o'qimaysiz? ")
# else:
#     print("nega baho olmading? ")
    

## agar 90 balandan yuqori bo'lsa, A, 80 dan baland bolsa B+, agar baho 70 dan baland bo'lsa, B. 


# 20.04.2026


# # input = userdan malumot olish

# ism = input("Ismingiz nima: ")

# yosh = int(input("Yoshingiz nechida: "))

# print(f"Salom mening ismim {ism} va yoshim {yosh} da")



####


# baho = int(input("Bahoyingiz? "))

# if baho == 5:
#     print("Zo'r baho, shunaqa o'qing")
# elif baho == 4:
#     print("Yaxshiyu, lekin yaxshiroq o'qing")
# elif baho == 3:
#     print("Bu 2 dan yaxshiyu, lekin o'qish kerak")
# elif baho == 2:
#     print("Nimaga yaxshi o'qimaysiz? ")
# else:
#     print("nega baho olmading? ")
    

#### 3

### for sikl

# for i in range(1,6):
#     print(i)


# mevalar = ["olma", "behi", "banan"]

# mevalar.append("qulupnay")

# for meva in mevalar:
#     print(meva)

### talabalar = [ ]


# for i in range(2,20,3):
#     print(i)


### while

# son = 1

# while son <= 5:
#     print(son)
#     son = son + 1


# for i in range(10):
#     if i == 5:
#         break
#     print(i)


## list vs tuple

# mevalar = ["olma", "behi", "banan"]

# mevalar.append("qulupnay")

# for meva in mevalar:
#     print(meva)



#### tuple

# t = (10,20,30)

# print(t[29])




####### Dictionary

# ism = "Ali"


# odam = {"ism": "Ali",
#         "yosh": 22}

# print(odam["ism"])

# uzbekiston / poytaxt, aholisi, moshina_brandi


### calculator. def bilan, 3 ta, 1 tasi amal uchun.+,-,*,/ agar buyruq + bo'lsa qo'shasiz, agar ....! 2 ta qiymatni ham inputdan olamiz

# a = int(input("Birinchi sonni kiriting: "))
# amal = input("Amalni kiriting: ")
# b = int(input("Ikkinchi son: "))
# def calculator(a, amal, b):
#     if amal == "+":
#         return a + b
    

# javob = calculator(a,amal,b)
# print(javob)
    

# def qoshish(a,b):
#     natija = a + b
#     return natija



# javob = qoshish(2,3)

# print(javob)

# a=int(input(("son kiriting: ")))
# amal=input("amal kiriting: ")
# b=int(input(("son kiriting: ")))

# def calculator (a, amal, b):
#     if amal == "+":
#         return a + b
#     elif amal == "-":
#         return a - b
#     elif amal == "*":
#         return a * b
#     elif amal == "/":
#         return a / b
#     else:
#         print("siz son kiritmagansiz")

# javob = calculator(a, amal, b)

# print(javob)


##### try / except

# try:
#     son = int(input("Son kiriting: "))
#     natija = 100 / son
#     print(natija)
# except ValueError:
#     print("Faqat son kiriting")
# except ZeroDivisionError:
#     print("0 ga bolish")



#######

# fayl larni ochish.



### "r" = faqat file dan o'qiydi. "w" = eski malumotni o'chirib fileni qaytadan yozadi.
### "a" = eski malumotga yangi malumot qo'shadi. "r+" = ham yozadi ham o'qiydi


# with open("fayl.txt", "a") as file:
#     file.write(". Salom men python code dan kelgan so'zman")
   

# # 1
# with open("fayl.txt", "r") as file:

#     raqam = 0
#     for i in file:
       
#         raqam += int(i)

#     print(raqam)


# 2


# sozlar = {"olma": "apple",
#           "qulupnay": "strawberry",
#           "banan": "banana",
#           }

# soz = input("Soz kiriting okajon:")



# if soz in sozlar:
#     print("Ingilizcha: ",sozlar[soz] )
# else:
#     print("Bu soz yoguuu")


# d = {"a": 1}

# k = input()

# try:
#     print(d[k])
# except:
#     print("yoq")


# class Odam:
#     def __init__(self,ism,yosh,kurs):
#         self.ism = ism
#         self.yosh = yosh
#         self.kurs = kurs

#     def darsga_keldi(self):
#         print(f"Darsga keldi, {self.ism} ")


# gulhayo = Odam("gulhayo", 20, "Ai")

# bekzod = Odam("Bekzod", 15, "Ai")

# gulhayo.darsga_keldi()

# bekzod.darsga_keldi()

# yangi class yarating Cat. Ism, yosh, color. 
# def meow. qaytarsun ism + salom Meow.




# class Mushuk:
#     def __init__(self,ism,yosh,color):
#         self.ism = ism
#         self.yosh = yosh
#         self.color = color

#     def salom_meov(self):
#         print(f"salom meov, {self.ism}")
#         print(f"sening ranging, {self.color}")
        
#     def info(self):
#         print(f"menning ismim, {self.ism}")
#         print(f"men, {self.yosh},yoshdaman")
#         print(f"mening rangim, {self.color}")
    
    
# mushu1 = Mushuk("keyt", 2, "sariq")
# mushu2 = Mushuk("tom",4,"qora")

# mushu2.info()

# mushu1.salom_meov()



#### Modullar bular python da oldindan yozilgan kodlar to'plami. Masalan math, random. 

# import math 
# import random
 
# # print(math.sqrt(25))# sqrt - bu kvadrat ildizni hisoblaydi.  4 x 4 = 16
# # print(math.pi) # pi - bu doiraning uzunligi va diametrining nisbati. 

# # print(random.randint(1, 1000)) # randint - bu ixtiyoriy sonni hisoblaydi.  1 dan 10 gacha

# mevalar = ["olma", "behi", "banan"]

# print(random.choice(mevalar))

##### randomdan foydalanib o'yin yasash


# import random

# print("O'yinga xush kelibsiz!")

# print("Men 1 dan 10 gacha son o'yladim")

# son = random.randint(1,10)

# urunish = 0

# while True:
#     print("o'ylagan sonim, siz buni bilmagandek tuting", son)
#     taxmin = int(input("Sonni taxmin qiling: "))
#     urunish += 1

#     if taxmin == son:
#         print(f"Tabriklayman! {urunish} urunishda topdingiz.")
#         break
#     elif taxmin < son:
#         print("Juda kichik, yana urunib ko'ring")
#     else:
#         print("Ozroq katta, yana uruning")




############

# Vazifa: "Tasodifiy Talaba" lug'ati
# talabalar nomli lug'at yarating. Unda 5 ta talabaning ismi (kalit) va ularning imtihon ballari (qiymat) bo'lsin.
# random modulidan foydalanib, lug'at ichidan tasodifiy bir talabaning ismini tanlab oling va uning balini ekranga chiqaring.

# Yordam: random.choice(list(talabalar.keys()))

# import random 

# talabalar = {
#     "Ali": 85, 
#     "Vali": 90, 
#     "Sali": 78, 
#     "Nali": 92, 
#     "Dali": 88
#     }

# tasodif_ism = random.choice(list(talabalar.keys()))

# tasodif_ball = talabalar[tasodif_ism]

# print(f"Talaba: {tasodif_ism}, Balli: {tasodif_ball}")


#


# 2-Vazifa: "Avtomobil" klassini yaratish
# Avto nomli klass yarating.
# __init__ metodi orqali avtomobilning model, rang va yil xususiyatlarini kiriting.

# Klassga malumot() nomli metod qo'shing, u avtomobil haqida to'liq ma'lumotni qaytarsin.
# Random modulidan foydalanib, avtomobilga tasodifiy ravishda 10 dan 100 gacha "tezlik" (km/soat) beruvchi metod yozing.



# #### string metodlari
# ## stringni katta kichik qilib beradi.

# ism = "ali"
# katta_ism = "ABDU"

# print(ism.upper())

# print(katta_ism.lower())

# ## string dagi bo'sh joylarni olib tashlaydi.

# ism2 = "bexruz"

# print(ism2.strip())

# ### replace - bu stringdagi biror qismni boshqasi bilan almashtirish.

# a = "Salom dunyo"

# print(a.replace("S", "H"))

# ### len - bu stringdagi belgilar sonini hisoblaydi.
# b = "hello"

# print(len(b))

# ### split - bu stringni bo'sh joyi yoki boshqa belgi bo'yicha bo'lib beradi.

# d = "Salom dunyo men o'quvchiman"

# print(d.split())

# print(f"Mening ismim {ism2} va men aytmoqchiman  {d}")

# ### capitalize bu bosh harfni katta qilib beradi

# ism4 = "gulhayo"
# print(ism4.capitalize())


# #### isalpha - bu stringdagi belgilar faqat harflardan iborat bo'lsa True. Bo'lmasa False
# ism8 = "gulhayo"
# print(ism8.isalpha())

# ### isdigit - bu faqat raqamlar iborat bolsa True, bolmasa False
# yosh = "20"
# print(yosh.isdigit())



# matn = input("Matn kiriting: ")

# teskari = matn[::-1]
# print("Teskari:", teskari)

# password = input("Parol kiriting: ")


# if not any(i.isupper() for i in password):
#     print(" Katta harf bolishi kerek")



# if not any(c.isupper() for c in password):
#     print("Parol katta harf bilan boshlanishi kerak!")



# matn = input("Matn kiriting: ")

# harf = sum(c.isalpha() for c in matn)
# raqam = sum(c.isdigit() for c in matn)
# space = matn.count(" ")

# print("Harf:", harf)
# print("Raqam:", raqam)
# print("Bo‘sh joy:", space)







# def check_password(password):
#     password = password.replace(" ", "")

#     has_upper = False
#     has_lower = False
#     has_digit = False

#     for char in password:
#         if char.isupper():
#             has_upper = True
#         if char.islower():
#             has_lower = True
#         if char.isdigit():
#             has_digit = True


#     if has_upper and has_lower and has_digit:
#         return f"Parol togri: {password}"
#     else:
#         return "Parol notogri! Katta harf, kichik harf va raqam bo‘lishi kerak."

# user_password = input("Parol kiriting: ")
# print(check_password(user_password))




# def parol_tekshirish(password):
#     password = password.replace(" ", "")

#     katta_bor = False
#     kichik_bor = False
#     raqam_bor = False

#     for char in password:
#         if char.isupper():
#             katta_bor = True
#         if char.islower():
#             kichik_bor = True
#         if char.isdigit():
#             raqam_bor = True

#     if katta_bor and kichik_bor and raqam_bor: 
#         return f"paroliz qabul qilindi", {password}
#     else:
#         return "Parolda katta harf, kichik harf va raqam bo'lishi kerak"


# parol = input("Parol kiriting: ")

# print(parol_tekshirish(parol))


##################.  my module dars


# import my_module

# # print(my_module.salom_berish("Ali"))


# a = int(input("Birinchi sonni kiriting: "))
# b = int(input("Ikkinchi sonni kirititing: "))

# print(my_module.qoshish(a, b))






# file_name = "xarajatlar.txt"

# def add_expense():
#     sana = input("Sana: ")
#     kategoriya = input("Kategoriya: ")
#     summa = input("Summa: ")

#     with open(file_name, "a") as file:
#         file.write(sana + "," + kategoriya + "," + summa + "\n")

#     print("Saqlandi!")


# def show_expenses():
#     with open(file_name, "r") as file:
#         for line in file:
#             print(line.strip())


# def total_expense():
#     total = 0

#     with open(file_name, "r") as file:
#         for line in file:
#             data = line.strip().split(",")
#             total += int(data[2])

#     print("Umumiy xarajat:", total)


# while True:
#     print("\n1 - Qo'shish")
#     print("2 - Ko'rish")
#     print("3 - Umumiy summa")
#     print("4 - Chiqish")

#     tanlov = input("Tanlang: ")

#     if tanlov == "1":
#         add_expense()

#     elif tanlov == "2":
#         show_expenses()

#     elif tanlov == "3":
#         total_expense()

#     elif tanlov == "4":
#         break



# def add_expense():
#     sana = input("Sana: ")
#     kategoriya = input("Kategoriya: ")
#     summa = input("Summa: ")

#     with open("expenses.txt", "a") as file:
#         file.write(sana + "," + kategoriya + "," + summa + "\n")

#     print("Saqlandi!")




# def show_expenses():
#     with open("expenses.txt", "r") as file:
#         for line in file:
#             print(line.strip())



# # add_expense()


# show_expenses()




#---------------


# sozi = str(input("sozi: "))

# tarjimasi = str(input("tarjimasi: "))

# def lugat():
#     with open("lugat.txt", "w") as f:
#         f.write(f"{sozi} {tarjimasi}")
#     lugat = {}

#     while True:
#         tanlov = input("1 - soz qo'shish, 2 - qidirish, 3 - chiqish: ")

#         if tanlov == "1":
#             soz = input("sozni kiriting: ")
#             tarjima = input("tarjimasini kiriting: ")
#             lugat[soz] = tarjima

#             print("qoshildi")

#         elif tanlov == "2":
#             soz = input("qidiriladigan sozni kiriting: ")

#             if soz in lugat:
#                 print(lugat[soz])
#             else:
#                 print("topilmadi")

#         elif tanlov == "3":
#             break


# lugat()


################

# def qoshish(a,b):

#     # a va b qiymatlarni summ ga to'g'itlab qo'shadi.
#     summ = a + b


#     return summ       

# print(qoshish(2,4))


# print(qoshish(2,4))

# # lambda bilan

# qoshish = lambda a, b: a + b

# print(qoshish(2,4))

# ism=lambda a,b: a+b

# print(ism("Yodgorbek","Salom"))


# ism = str(input("Ism: "))

# name = lambda ism: (f"salom {ism}")

# print(name(ism))


# ism = str(input("ismingizni kiriting: "))

# salom_berish = lambda ism: (f"salom {ism}")

# print(nn(ism))




# ism = (lambda x: f"Salom, {x}!")(input("Ismingizni kiriting: "))

# print(ism)

# salom  = lambda  ism = input("ism:"): f"salom{ism}"
# print(salom ())


#-------------




# matn = input("Matn kiriting: ")

# # So'zlarga ajratish
# sozlar = matn.split()

# print("\n--- Tahlil natijasi ---")

# # Umumiy so'zlar soni
# print("Jami so'zlar soni:", len(sozlar))

# # Har bir so'zni tahlil qilish
# for i, soz in enumerate(sozlar, start=1):
#     print(f"\n{i}-so'z: {soz}")
#     print("Uzunligi:", len(soz))
#     print("Katta harf bilan boshlanadi:", soz[0].isupper())
#     print("Faqat harflardan iborat:", soz.isalpha())