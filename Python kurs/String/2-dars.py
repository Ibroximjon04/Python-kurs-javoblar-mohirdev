# Bu metodlar matnning boshi va oxiridagi bo'sh joylarni olib tashlaydi.

# - `lstrip()` — matn boshidagi bo'shliqni,
# - `rstrip()` – matn oxiridagi bo'shliqni,
# - `strip()` — matn boshi va oxiridagi bo'shliqlarni olib tashlaydi

# meva = "     olma     "
# print(meva)
# print("Men " + meva.lstrip() + " yaxshi ko'raman")
# print("Men " + meva.rstrip() + " yaxshi ko'raman")
# print("Men " + meva.strip() + " yaxshi ko'raman")
# print("Men " + meva + " yaxshi ko'raman")


# ism = "     ibrohimjon     "
# print(ism)
# print("menning ismim" + " " + ism.lstrip() + " " + "talabaman")
# print("menning ismim" + " " + ism.rstrip() + " " + "talabaman")
# print("menning ismim" + " " + ism.strip() + " " + "talabaman")


# 

mahsulotlar = ['un', "yog'", "sovun", 'tuxum', 'piyoz',
               'kartoshka', 'olma', 'banan', 'uzum', 'qovun']


savat = []
for n in range(5):
    mahsulot = input(f"Savatga {n+1}-mahsulotni qo'shing: ")
    if mahsulot:
        savat.append(mahsulot)
        
savat = [mahsulot.strip() for mahsulot in savat]
if savat:
    for mahsulot in savat:
        if mahsulot in mahsulotlar:
                print(f"Do'konimizda {mahsulot} bor")
        else:
                print(f"Do'konimizda {mahsulot} yo'q")
else: 
    print("Savatingiz bo'sh")            