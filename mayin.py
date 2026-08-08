import random
karakterler = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
sifer_uzunlugu = int(input("Şifre uzunluğunu giriniz: "))
sifre = ""
for i in range(sifer_uzunlugu):
    sifre += random.choice(karakterler)
print(sifre)
