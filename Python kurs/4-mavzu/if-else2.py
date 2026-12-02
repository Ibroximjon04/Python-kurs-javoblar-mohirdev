# son = int(input("Juft son kiriting:"))
# if son % 2 == 0:
#     print("Rahmat!")
# else:
#     print("Bu juft son emas.")

# yosh = int(input("Yoshingizni kiriting:"))

# if yosh < 4 or (yosh >60 and yosh < 120):
#     print(f"Chipta {0} so'm")
# elif yosh < 18:
#     print(f"Chipta {10000} so'm")
# elif yosh >= 18 and yosh <= 60:
#     print(f"Chipta {20000} so'm")
# else:
#     print("Yoshingizni noto'g'ri kiritdingiz")

# print("2 ta son kiriting")
# son = int(input("1-Sonni kiriting:"))
# son2 = int(input("2-sonni kiriting:"))

# if son > son2:
#     print(f"{son} katta son")
# elif son < son2:
#     print(f"{son2} katta son")
# else:
#     print("Sonlar teng")    

# mahsulotlar = ["olma", "anor", "uzum", 
#                "anjir", "shaftoli", "banan",
#                "tarvuz", "qovun", "gilos", "nok"]
# savat = []
# print("5 ta mahsulot kiriting")
# for mahsulot in range(5):
#     savat.append(input(f"{mahsulot + 1}-mahsulot\t"))
# if savat:
#     mavjud_mahsulotlar = []
#     yoq_mahsulotlar = []
#     for mahsulot in savat:
#         if mahsulot in mahsulotlar:
#             mavjud_mahsulotlar.append(mahsulot)
#             # print(f"{mahsulot} do'konimizda bor")
#         else:
#             yoq_mahsulotlar.append(mahsulot)
            # print(f"{mahsulot} do'konimizda yo'q")
    # if mavjud_mahsulotlar:
    #     print("Do'konimizda bor:" + f"{mavjud_mahsulotlar}")
    # if yoq_mahsulotlar:
    #     print("Do'konimizda yo'q:" + f"{yoq_mahsulotlar}")

# foydalanuvchilar = ["Ali", "Vali", "Hasan", "Husan", "Olim"]
# login = input("Yangi login tanlang:")
# if login in foydalanuvchilar:
#     print("Login band, boshqa login tanlang!")
# else:
#     print("Xush kelibsiz!")

son = int(input("Istalgan son kiriting:"))
for s in range(2, 11):
    if not (son % s):
        print(f"{son} soni {s} ga qoldiqsiz bo'linadi")