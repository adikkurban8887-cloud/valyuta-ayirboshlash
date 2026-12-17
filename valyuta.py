
valyuta_kurslari = {
    "dollar": 12200,
    "rubl": 147,
    "tenge": 26,
    "so'm": 1,
}
qoljetimli_valyutalar = list(valyuta_kurslari.keys())


def menyuni_korsetiw():
    """Bas menyudi ekranga shiqaradi: 1. Kurslar, 2. Ayirbaslaw, 3. Shiqiw."""
    print("\n--- VALYUTA AYIRBASLAW MENYUSI ---")
    print("1. Kurslardi koriw")
    print("2. Valyuta ayirbaslaw")
    print("3. Shiqiw")


def kurslardi_korsetiw():
    """Har bir valyutanin 1 birligi neshe som ekenligin korsetedi."""
    print("\nValyuta kurslari (1 birlik ushin):")
    for valyuta_ati, kurs_bahasi in valyuta_kurslari.items():
        if valyuta_ati != "som":
            print(f"- {valyuta_ati}: {kurs_bahasi} som")


def esaplaw(qaysi_valyutadan, qaysi_valyutaga, summa_muqdari):
    """Summano daslep somqa, keyin kerekli valyutaqa otkeredi ham natiyjedi qaytaradi."""
    somdagi_summa = summa_muqdari * valyuta_kurslari[qaysi_valyutadan]
    natija = somdagi_summa / valyuta_kurslari[qaysi_valyutaga]
    return round(natija, 2)


def ayirbaslaw_orinlaw():
    """Qaysi valyutadan, qaysi valyutaqa ham qansha muqdarda ayirbaslawdi soraydi.
    Natiyjedi 2 onliq sanqa shekem yaxlitlap shiqaradi. Valyuta bolmasa 'Bunday valyuta joq',
    muqdar 0 yamasa onnan kishi bolsa 'Muqdar qateli' dep shiqaradi."""
    print(f"\nQoljetimli valyutalar: {', '.join(qoljetimli_valyutalar)}")
    qaysi_valyutadan = input("Qaysi valyutadan ayirbaslaysiz? ").strip().lower()
    qaysi_valyutaga = input("Qaysi valyutaqa ayirbaslaysiz? ").strip().lower()

   
    if (
        qaysi_valyutadan not in valyuta_kurslari
        or qaysi_valyutaga not in valyuta_kurslari
    ):
        print("Bunday valyuta joq")
        return


    try:
        summa_muqdari = float(input("Ayirbaslanatuqin muqdardi kiritin: "))
    except ValueError:
        print("Muqdar qateli")
        return

    if summa_muqdari <= 0:
        print("Muqdar qateli")
        return


    almasqan_summa = esaplaw(qaysi_valyutadan, qaysi_valyutaga, summa_muqdari)
    print(
        f"{summa_muqdari} {qaysi_valyutadan} = {almasqan_summa} {qaysi_valyutaga}"
    )


def tiykargi_funksiya():
    """Tiykarqi funksiya: menyudi while cikli jardeminde qaytalaydi."""
    while True:
        menyuni_korsetiw()
        tanlaw = input("ameldi tanlan (1-3): ").strip()

        if tanlaw == "1":
            kurslardi_korsetiw()
        elif tanlaw == "2":
            ayirbaslaw_orinlaw()
        elif tanlaw == "3":
            print("Xayr!")
            break
        else:
            print("Bunday amel joq")


tiykargi_funksiya()