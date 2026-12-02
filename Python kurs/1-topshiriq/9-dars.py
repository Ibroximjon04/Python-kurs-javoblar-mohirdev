# ismlar = ["Ali", "Vali", "Soli", "Guli", "Nodira"]
# for habar in ismlar:
#     print(f"Salom, {habar}!")
# print(f"Kod {len(ismlar)} marta takrorlandi.")

# for son in range(10,101):
#     print(f"{son} sonining 3 darajasi {son**3} ga teng.")

# kinolar = []
# print("Sevimli kinolaringizni 5 ta nomini kiriting. \t ")

# for kino in range(5):
#     kinolar.append(input(f'{kino+1} - kino nomi:').title())
# print(kinolar)


soni = int(input("Salom, bugun nechta odam bilan suhbatlashdingiz? \t "))
ismlar = []
for k in range(soni):
    ismlar.append(input(f'{k+1} - suhbatlashgan odamingiz ismi:').title())
print(ismlar)