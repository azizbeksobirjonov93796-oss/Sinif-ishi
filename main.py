# 1
print("1")

while True:
    kitob = input("Yaxshi ko'rgan kitobingizni kiriting tugadi - tohtatish: ")

    if kitob.lower() == "tugadi":
        print("1-masala tugadi.\n")
        break

    print("Siz kiritdingiz:", kitob)


# 2
print("2")

while True:
    yosh = input("Yoshingizni kiriting exit yoki chiqish - tohtadish va chqish: ")

    if yosh.lower() == "exit" or yosh.lower() == "chiqish":
        print("2-masala tugadi.\n")
        break

    yosh = int(yosh)

    if yosh < 7:
        print("Chipta narxi 2000 som")
    elif yosh <= 18:
        print("Chipta narxi 3000 som")
    elif yosh <= 65:
        print("Chipta narxi 10000 som")
    else:
        print("Siz uchun kirish bepul")


#3
print("3")

savol = "Kiritilgan sonning ildizini qaytaruvchi dastur\n"
savol += "Musbat son kiriting\n"
savol += "Dasturni to'xtatish uchun 'tugatish' deng "

while True:
    qiymat = input(savol)

    if qiymat.lower() == "tugatish":
        print("Dastur tugadi.")
        break

    qiymat = float(qiymat)

    if qiymat < 0:
        print("Musbat son kiriting!")
        continue

    ildiz = qiymat ** 0.5
    print(f"{qiymat} ning ildizi {ildiz} ga teng.")