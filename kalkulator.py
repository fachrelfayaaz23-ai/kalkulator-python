#Aplikasi Kalkulator sedrhana

# ------------------------------------------Fungsi-fungsi operasinya------------------------------
def tambah(x, y):
    return x + y

def kurang(x, y):
    return x - y

def kali(x, y):
    return x * y

def bagi(x, y):
    return x / y

def pangkat(x, y):
    return x ** y

def sisabagi(x, y):
    return x % y

def akar(x):
    return x ** 0.5

def clear():
    print("\n" * 100)

#-------------ans----------
ans = 0
# ---------------------------------------------UI (ceritanya)----------------------------------
while True:
    print("--------------------------------------------------------------------------")
    print("        APLIKASI KALKULATOR SEDERHANA")
    print("--------------------------------------------------------------------------")
    print("""menu operasi:
        1. Tambah
        2. Kurang
        3. Kali
        4. Bagi
        5. Pangkat
        6. Sisa Bagi
        7. Akar kuadrat""")
    print("ans: ", ans)
    pilihan = input("Pilih menu (1/2/3/4/5/6/7): ")
    if pilihan in ('1', '2', '3', '4', '5', '6'):
        x = input("Masukkan angka pertama: ")
        if x == 'ans':
            x = ans
        else:
                x = float(x)
        y = input("Masukkan angka kedua: ")
        if y == 'ans':
            y = ans
        else:
            y = float(y)
        if pilihan == '1':
            hasil = tambah(x, y)
            print(f"Hasil: {x} + {y} = {hasil}")
        elif pilihan == '2':
            hasil = kurang(x, y)
            print(f"Hasil: {x} - {y} = {hasil}")
        elif pilihan == '3':
            hasil = kali(x, y)
            print(f"Hasil: {x} * {y} = {hasil}")
        elif pilihan == '4':
            if y == 0:
                print("Error: Pembagian dengan nol tidak diperbolehkan.")
                continue
            hasil = bagi(x, y)
            print(f"Hasil: {x} / {y} = {hasil}")
        elif pilihan == '5':
            hasil = pangkat(x, y)
            print(f"Hasil: {x} ^ {y} = {hasil}")
        elif pilihan == '6':
            hasil = sisabagi(x, y)
            print(f"Hasil: {x} % {y} = {hasil}")
    elif pilihan == '7':
        x = input("Masukkan angka: ")
        if x == 'ans':
            x = ans
        else:
            x = float(x)
        hasil = akar(x)
        print(f"Hasil: √{x} = {hasil}")
    else:
        print("Pilih yang bener woy")
        continue
    ans = hasil

    balik = input("Apakah anda ingin melakukan operasi lain? (y/n): ")
    if balik != 'y':
        clear()
        print("--------------------------------------------------------------------------")
        print("Terima kasih telah menggunakan kalkulator sederhana ini! :D")
        print("--------------------------------------------------------------------------")
        break
    clear()
    