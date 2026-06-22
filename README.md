<div align="center">
  <h1>Database Bank Sentral</h1>
  <p>Aplikasi konsol berbasis Python untuk mengelola riwayat transaksi bank sentral dengan sistem CRUD menggunakan file teks murni sebagai basis data.</p>
</div>

<p align="center">
  <img src="https://img.shields.io/badge/Python-%3E%3D3.x-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Interface-CLI-lightgrey?logo=gnu-bash&logoColor=white" alt="Interface">
</p>

---

Database Bank Sentral adalah aplikasi konsol berbasis Python untuk mengelola data riwayat transaksi bank sentral. Mengimplementasikan siklus pemrosesan CRUD (Create, Read, Update, Delete) konvensional menggunakan pemrosesan file teks murni (`data_transaksi.txt`) sebagai penyimpan basis data tanpa RDBMS.

## Daftar Isi

- [Fitur](#fitur)
- [Konsep dan Arsitektur](#konsep-dan-arsitektur)
- [Struktur Repository](#struktur-repository)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Manajemen dan Operasional](#manajemen-dan-operasional)
- [Lisensi](#lisensi)

---

## Fitur

| Fitur | Deskripsi |
| --- | --- |
| Read (Lihat Histori) | Menampilkan seluruh rekam data transaksi dalam format tabel terstruktur di dalam konsol. |
| Create (Tambah Data) | Mencatat transaksi baru (nama, jumlah nominal, dan jenis transaksi transfer/penarikan). Sistem memproses penambahan metadata waktu (timestamp) dan ID unik string (primary key) secara otomatis. |
| Update (Perbaiki Data) | Memodifikasi parameter nama, jumlah nominal, atau tipe transaksi pada entri spesifik berdasarkan nomor indeks data. |
| Delete (Hapus Data) | Menghapus catatan transaksi secara permanen berdasarkan nomor indeks referensi. |

---

## Konsep dan Arsitektur

Program mengeksekusi logika I/O file secara langsung melalui operasi standar Python tanpa RDBMS, menggunakan sistem penulisan baris pada berkas `data_transaksi.txt`. Seluruh operasi manipulasi teks dikoordinasikan oleh modul `CRUD/` terpisah untuk mengisolasi logika manajemen basis data dari antarmuka navigasi utama.

```text
+---------------------------+
|    Pengguna (Konsol CLI)  |
+---------------------------+
              |
              v
+---------------------------+
|         main.py           |
|     (Menu Navigasi)       |
+---------------------------+
              |
              v
+---------------------------+
|       Modul CRUD/         |
|                           |
|  Database.py   View.py    |
|  Operasi.py    Util.py    |
+---------------------------+
              |
              v
+---------------------------+
|    data_transaksi.txt     |
|      (Flat File DB)       |
+---------------------------+
```

---

## Struktur Repository

```
CRUDbank/
├── main.py                  Entry point, menampilkan menu navigasi utama program.
├── CRUD/
│   ├── __init__.py          Berkas inisialisasi standar paket modul lokal Python.
│   ├── Database.py          Fungsi inisialisasi awal dan validasi eksistensi berkas database.
│   ├── Operasi.py           Fungsi I/O utama untuk membaca, menyisipkan, dan menimpa baris teks pada berkas penyimpanan.
│   ├── View.py              Modul CLI untuk validasi penerimaan input pengguna dan pencetakan output tabel.
│   └── Util.py              Fungsi pembantu independen untuk menghasilkan ID unik setiap transaksi.
├── data_transaksi.txt       Basis data flat file yang menyimpan seluruh entri transaksi secara persisten.
└── README.md
```

---

## Prasyarat

| Komponen | Spesifikasi / Versi | Keterangan |
| --- | --- | --- |
| Python | >= 3.x | Diperlukan sebagai interpreter untuk mengeksekusi skrip program. Tidak ada dependensi eksternal; seluruh modul yang digunakan adalah bagian dari pustaka standar Python. |

---

## Instalasi

```bash
git clone https://github.com/hilmyah/CRUDbank.git
cd CRUDbank
```

Tidak ada langkah instalasi dependensi tambahan; program hanya menggunakan modul bawaan Python.

---

## Manajemen dan Operasional

Pastikan direktori aktif terminal menunjuk ke root folder proyek, lalu eksekusi skrip utama:

```bash
python main.py
```

Program akan memuat menu pilihan teks interaktif. Berikan input berupa angka yang sesuai dengan instruksi konsol untuk menjalankan operasi database.

---

## Lisensi

Repository ini tidak memiliki berkas `LICENSE`. Status lisensi belum dideklarasikan secara resmi.
