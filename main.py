from operasi_dasar_LEON import tambah, kurang
from operasi_lanjut_YEHESKIEL import kali, bagi
from operasi_tambahan_VIJAZ import pangkat, sisa_bagi
from operasi_ekstra_JORDAN import persen, rata_rata


def minta_angka(pesan):
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("Input harus berupa angka, coba lagi.")


def tampilkan_menu():
    print("\n=== KALKULATOR SEDERHANA ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("5. Pangkat")
    print("6. Sisa Bagi")
    print("7. Persen")
    print("8. Rata-rata")
    print("0. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (0-8): ")

        if pilihan == "0":
            print("Terima kasih sudah memakai kalkulator!")
            break
        if pilihan not in ["1", "2", "3", "4", "5", "6", "7", "8"]:
            print("Pilihan tidak valid.")
            continue

        a = minta_angka("Masukkan angka pertama: ")
        b = minta_angka("Masukkan angka kedua: ")

        if pilihan == "1":
            hasil = tambah(a, b)
        elif pilihan == "2":
            hasil = kurang(a, b)
        elif pilihan == "3":
            hasil = kali(a, b)
        elif pilihan == "4":
            hasil = bagi(a, b)
        elif pilihan == "5":
            hasil = pangkat(a, b)
        elif pilihan == "6":
            hasil = sisa_bagi(a, b)
        elif pilihan == "7":
            hasil = persen(a, b)
        else:
            hasil = rata_rata(a, b)

        print("Hasil:", hasil)


if __name__ == "__main__":
    main()