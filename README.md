# Penugasan Portofolio Ristek
repo ini berisi penugasan portofolio saya untuk ormawaeksekutifpku bidang riset dan teknologi. saya memilih pilihan coding, yaitu membuat kalkulator sederhana. untuk penjelasannya bisa di cek dibawah ini. kalau mau lebih enak bisa cek langsung web yang saya buat aja untuk tambahan portofolio [chapler.my.id](https://chapler.my.id/) (disarankan buka lewat laptop)

tambahan untuk laporan singkat dalam berbentuk pdf bisa dicek disini: https://drive.google.com/drive/folders/1ksZ6qyxc8-_2Kr53iBswAOLRBUVor0at?usp=sharing
## Kalkulator simpel
Simpelnya ini kalkulator sederhana, dibuat pake python dengan tingkat kesulitan rendah dan menggunakan kode kode basic aja tanpa gunakan library tambahan. dibuat manual gak pake AI

### Fitur
Fitur-fitur yang dipakai disini kurang lebih seperti ini:
- penjumlahan
- pengurangan
- perkalian
- pembagian
- pangkat
- sisa bagi
- akar kuadrat
- fitur ANS sebagai hasil dari operasi sebelumnya

### Teknologi
- Bahasa: Python 3.14 (versi lain yang masih python 3 harusnya aman aja)
- Gak pake library tambahan sama sekali, jadi gak perlu install apa apa lewat `pip`
- Jalannya di terminal (CLI)

### Cara Menjalankan
Cara menjalankannya
1. download python dengan versi terbaru dan VSCODE(opsional)
2. clone repo ini atau download aja (pencet tombol ijo "code" dan download zip )
3. eksekusinya bisa pakai terminal atau kalau mau gampang pake VS CODE dan run disana

Kalau lewat terminal, masuk dulu ke folder repo nya terus ketik:
```
python kalkulator.py
```

### Cara Penggunaan
Diawal akan ada judul dan menu operasi, nilai ans, dan input pilihan menu. (nilai ans di awal = 0)
masukkan angkanya saja dari nomor nomor menu tersebut. selanjutnya akan ada input angka, bisa di isi menggunakan angka atau ans.
kemudian hasil akan keluar dan akan muncul pilihan untuk melanjutkan operasi atau selesai.
jika memilih keluar maka program akan tutup.
jika memilih lanjut maka akan ulang ke awal dengan nilai ans berubah sesuai hasil sebelumnya.
khusus untuk bagian pembagian tidak bisa input angka 0 dan bagian akar kuadrat hanya input 1 nilai.

kurang lebih flowchartnya seperti ini:

![Flowchart Kalkulator](flowchart-kalkulator.png)

## Contoh Input & Output
Contoh 1, perhitungan biasa (7 + 3):
```
--------------------------------------------------------------------------
        APLIKASI KALKULATOR SEDERHANA
--------------------------------------------------------------------------
menu operasi:
        1. Tambah
        2. Kurang
        3. Kali
        4. Bagi
        5. Pangkat
        6. Sisa Bagi
        7. Akar kuadrat
ans:  0
Pilih menu (1/2/3/4/5/6/7): 1
Masukkan angka pertama: 7
Masukkan angka kedua: 3
Hasil: 7.0 + 3.0 = 10.0
Apakah anda ingin melakukan operasi lain? (y/n): y
```

Contoh 2, lanjut pake ans (hasil tadi dikali 2):
```
ans:  10.0
Pilih menu (1/2/3/4/5/6/7): 3
Masukkan angka pertama: ans
Masukkan angka kedua: 2
Hasil: 10.0 * 2.0 = 20.0
Apakah anda ingin melakukan operasi lain? (y/n): n
--------------------------------------------------------------------------
Terima kasih telah menggunakan kalkulator sederhana ini! :D
--------------------------------------------------------------------------
```

### Struktur Kode
Semuanya ada di satu file `kalkulator.py`, isinya kurang lebih dibagi jadi 3 bagian:
1. **Fungsi fungsi operasi**: tiap operasi dibikin fungsi sendiri pake `def` (`tambah`, `kurang`, `kali`, `bagi`, `pangkat`, `sisabagi`, `akar`), plus fungsi `clear` buat bersihin layar.
2. **Variabel `ans`**: nyimpen hasil operasi terakhir, awalnya 0. Kalau pas input ngetik `ans`, angkanya diganti sama nilai ini.
3. **Perulangan utama**: pake `while True` biar programnya jalan terus. Di dalemnya ada `if` / `elif` buat milih operasi sesuai menu, `continue` buat balik ke menu kalau ada error, sama `break` buat keluar dari loop.

## Pembuat
Fachrel Fayaaz Hibatullah, SB IPB 63.
