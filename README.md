# Kalkulator Python Sederhana - HACKERPRO

## Pendahuluan

Kalkulator Python Sederhana adalah program berbasis terminal yang membantu pengguna melakukan perhitungan dasar tanpa aplikasi tambahan. Pengguna memilih operasi dari menu, memasukkan dua angka, lalu program menampilkan hasilnya. Program ini dibuat oleh Kelompok HACKERPRO sebagai tugas mata kuliah Pengenalan Pemrograman, sekaligus sebagai latihan kolaborasi menggunakan Git dan GitHub (branch, commit, Pull Request, dan merge).

## Fitur Utama

Program kalkulator ini memiliki 8 fitur operasi:

| Menu | Fitur | Keterangan |
|------|-------|------------|
| 1 | Tambah | Menjumlahkan dua angka |
| 2 | Kurang | Mengurangkan angka pertama dengan angka kedua |
| 3 | Kali | Mengalikan dua angka |
| 4 | Bagi | Membagi angka pertama dengan angka kedua |
| 5 | Pangkat | Memangkatkan angka pertama dengan angka kedua |
| 6 | Sisa Bagi | Menghitung sisa pembagian |
| 7 | Persen | Menghitung angka pertama persen dari angka kedua |
| 8 | Rata-rata | Menghitung rata-rata dua angka |

Fitur pendukung:
- Validasi input: jika pengguna memasukkan huruf, program meminta angka lagi.
- Penanganan pembagian dengan nol: menampilkan pesan error, program tidak berhenti.
- Menu berulang: kalkulator terus berjalan sampai pengguna memilih menu 0 (Keluar).
## Panduan Instalasi

1. Pasang Python 3 dari https://www.python.org/downloads. Saat pemasangan, centang "Add python.exe to PATH". Cek dengan perintah python --version.
2. Pasang Git dari https://git-scm.com/downloads, lalu cek dengan perintah git --version.
3. Unduh proyek:

```bash
git clone https://github.com/JordanMoses-DEV/Kalkulator-Python-kelompokHACKERPRO.git
```


4. Masuk ke folder proyek:

```bash
cd Kalkulator-Python-kelompokHACKERPRO
```


Program hanya memakai fitur bawaan Python, jadi tidak perlu pip install apa pun.

## Panduan Menjalankan

Jalankan perintah berikut di terminal dari dalam folder proyek:

```bash
python main.py
```


Jika python tidak dikenali di Windows, gunakan py main.py.

Contoh penggunaan:


=== KALKULATOR SEDERHANA ===
1. Tambah
2. Kurang
3. Kali
4. Bagi
5. Pangkat
6. Sisa Bagi
7. Persen
8. Rata-rata
0. Keluar
Pilih menu (0-8): 1
Masukkan angka pertama: 5
Masukkan angka kedua: 3
Hasil: 8.0


Ketik 0 lalu Enter untuk keluar dari program.

## Dokumentasi Teknis

### Struktur File

| File | Isi |
|------|-----|
| `main.py` | Menu utama dan alur program |
| `operasi_dasar_LEON.py` | Fungsi tambah dan kurang |
| `operasi_lanjut_YEHESKIEL.py` | Fungsi kali dan bagi |
| `operasi_tambahan_VIJAZ.py` | Fungsi pangkat dan sisa bagi |
| `operasi_ekstra_JORDAN.py` | Fungsi persen dan rata-rata |

### Flowchart

```mermaid
flowchart TD
    A([Mulai]) --> B[Tampilkan menu 0 sampai 8]
    B --> C[Pengguna memilih menu]
    C --> D{Pilihan}
    D -- "0" --> Z([Selesai])
    D -- "Tidak valid" --> B
    D -- "1 sampai 8" --> E[Input angka pertama dan kedua]
    E --> F[Panggil fungsi operasi sesuai menu]
    F --> G{"Pembagi 0 pada menu 4 atau 6?"}
    G -- Ya --> H[Pesan error]
    G -- Tidak --> I[Hitung hasil]
    H --> J[Tampilkan hasil]
    I --> J
    J --> B
```

### Penjelasan

1. Program dimulai dan menampilkan menu.
2. Pengguna memilih menu. Jika memilih 0, program selesai. Jika pilihan tidak valid, menu ditampilkan lagi.
3. Untuk menu 1 sampai 8, program meminta dua angka. Input selain angka ditolak dan diminta ulang.
4. Program memanggil fungsi yang sesuai dari file operasi.
5. Pada menu 4 (bagi) dan 6 (sisa bagi), jika angka kedua adalah 0, program menampilkan pesan error.
6. Hasil ditampilkan, lalu program kembali ke menu.

## Daftar Kontributor

| Nama | NIM | Akun GitHub | Peran |
|------|-----|-------------|-------|
| Jordan Moses Tolongan | 260211060116 | [JordanMoses-DEV](https://github.com/JordanMoses-DEV) | Project Maintainer |
| Leon Langi | 260211060034 | [leon26-web](https://github.com/leon26-web) | Contributor |
| Vijaz Nataniel Sondakh | 260211060136 | [Vijaz-sondakh](https://github.com/Vijaz-sondakh) | Contributor |
| Yeheskiel Natan Tangkawarouw | 260211060101 | [natantangkawarouw](https://github.com/natantangkawarouw) | Contributor |

