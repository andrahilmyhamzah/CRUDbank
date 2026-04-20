# Database Bank Sentral

Proyek ini adalah aplikasi konsol berbasis Python untuk mengelola data riwayat transaksi bank sentral. Aplikasi ini mengimplementasikan sistem CRUD (Create, Read, Update, Delete) sederhana dengan menggunakan file teks murni (`data_transaksi.txt`) sebagai basis data utama.

## Fitur

1. **Lihat History Transaksi (Read)**: Menampilkan seluruh data transaksi bank dalam format tabel di konsol.
2. **Tambahkan Data Baru (Create)**: Menambahkan catatan transaksi baru yang mencakup nama, jumlah uang, dan jenis transaksi (transfer/penarikan). Program akan secara otomatis mencetak waktu pembuatan (timestamp) dan ID acak (primary key).
3. **Perbaiki Data (Update)**: Mengubah data transaksi yang sudah ada berdasarkan nomor indeks. Pengguna dapat mengubah nama, jumlah, atau jenis transaksi.
4. **Hapus Data (Delete)**: Menghapus catatan transaksi tertentu berdasarkan nomor indeks.

## Struktur Direktori

* `main.py`: File utama untuk menjalankan aplikasi. Berisi menu navigasi utama.
* `CRUD/`: Modul yang berisi logika utama aplikasi.
  * `__init__.py`: File inisialisasi modul CRUD.
  * `Database.py`: Berisi fungsi untuk melakukan inisialisasi dan pengecekan file database.
  * `Operasi.py`: Berisi fungsi-fungsi inti untuk memanipulasi file teks (membaca, menulis, menimpa data).
  * `View.py`: Berisi antarmuka baris perintah (CLI) untuk meminta input dari pengguna dan mencetak output.
  * `Util.py`: Berisi fungsi utilitas tambahan seperti pembuat string acak untuk ID transaksi.
* `data_transaksi.txt`: Basis data berformat teks rata kiri yang menyimpan semua entri secara persisten.

## Cara Menjalankan

1. Pastikan Python 3.x sudah terinstal di sistem operasi Anda.
2. Buka terminal atau command prompt.
3. Arahkan direktori aktif ke dalam folder tempat `main.py` berada.
4. Jalankan perintah berikut:
   `python main.py`
5. Ikuti petunjuk yang muncul pada menu di layar.