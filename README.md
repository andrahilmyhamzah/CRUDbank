# Database Bank Sentral

Aplikasi konsol berbasis Python untuk mengelola data riwayat transaksi bank sentral. Mengimplementasikan siklus pemrosesan CRUD (Create, Read, Update, Delete) konvensional dengan menggunakan pemrosesan file teks murni sebagai penyimpan basis data.

![Python](https://img.shields.io/badge/Python-%3E%3D3.x-3776AB?logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-CLI-lightgrey?logo=gnu-bash&logoColor=white)

## Fitur

| Fitur | Deskripsi |
| --- | --- |
| Read (Lihat Histori) | Menampilkan seluruh rekam data transaksi dalam format tabel terstruktur di dalam konsol. |
| Create (Tambah Data) | Mencatat transaksi baru (nama, jumlah nominal, dan jenis transaksi transfer/penarikan). Sistem memproses penambahan metadata waktu (timestamp) dan ID unik string (primary key) secara otomatis. |
| Update (Perbaiki Data) | Memodifikasi parameter nama, jumlah nominal, atau tipe transaksi pada entri spesifik berdasarkan nomor indeks data. |
| Delete (Hapus Data) | Menghapus catatan transaksi secara permanen berdasarkan nomor indeks referensi. |

## Konsep dan Arsitektur

Program ini mengeksekusi logika I/O file secara langsung melalui operasi standar Python. Skrip menghindari pemakaian RDBMS dan menggunakan sistem penulisan baris pada berkas `data_transaksi.txt`. Seluruh operasi manipulasi teks dikoordinasikan oleh modul `CRUD` terpisah untuk menduplikasi interaksi manajemen basis data secara terisolasi.

## Prasyarat

| Komponen | Spesifikasi / Versi | Keterangan |
| --- | --- | --- |
| Lingkungan Eksekusi | Python 3.x | Diperlukan sebagai interpreter untuk mengeksekusi skrip program utama. |

## Instalasi

1. Lakukan kloning repository atau unduh arsip proyek ke dalam komputer lokal:
```bash
git clone [https://github.com/hilmyah/CRUDbank.git](https://github.com/hilmyah/CRUDbank.git)
cd CRUDbank

```

## Struktur Direktori

| Direktori/File | Fungsi |
| --- | --- |
| `main.py` | Titik masuk (entry point) utama untuk memulai program dan menampilkan menu navigasi antarmuka. |
| `CRUD/` | Folder paket modul yang merangkum logika pemrosesan data sistem. |
| `CRUD/__init__.py` | Berkas instruksi standar inisialisasi modul lokal Python. |
| `CRUD/Database.py` | Fungsi utilitas untuk melakukan inisialisasi awal dan validasi eksistensi berkas database target. |
| `CRUD/Operasi.py` | Fungsi instruksi I/O utama untuk membaca, menyisipkan, dan menimpa baris teks di dalam berkas penyimpanan. |
| `CRUD/View.py` | Modul antarmuka baris perintah untuk validasi penerimaan masukan pengguna dan pencetakan luaran tabel. |
| `CRUD/Util.py` | Fungsi pembantu independen untuk menghasilkan identifikasi unik transaksi. |
| `data_transaksi.txt` | Basis data bentuk teks rata kiri yang menyimpan seluruh entri rekaman pengguna secara persisten. |

## Manajemen dan Operasional

Gunakan terminal atau command prompt, pastikan rute direktori menunjuk ke lokasi file root aplikasi, lalu eksekusi skrip utama:

```bash
python main.py

```

Sistem akan memuat menu pilihan teks interaktif. Berikan input berupa angka atau karakter yang sesuai dengan instruksi konsol untuk melakukan operasi database.
