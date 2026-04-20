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

---

### Analisis Perbaikan yang Diperlukan pada Kode

Berdasarkan kode yang dilampirkan, program dapat berjalan, namun ada beberapa masalah logika, redundansi, dan bug tersembunyi yang perlu diperbaiki:

**1. Urutan Argumen Parameter yang Tertukar (Bug Utama)**
Pada file `View.py`, ketika memanggil fungsi `create` dan `update`, urutan parameter tidak sesuai dengan definisi fungsi di `Operasi.py`.
* Di `Operasi.py`, definisi fungsinya adalah `def create(nama, jumlah, jenis):`
* Namun di `View.py` (`create_console`), pemanggilannya adalah `Operasi.create(jumlah, nama, jenis)`
* Hal yang sama terjadi di fungsi `update`. Di `Operasi.py`: `update(no_transaksi, pk, date_add, nama, jumlah, jenis)`. Di `View.py`: `Operasi.update(no_transaksi, pk, date_add, jumlah_str, nama, jenis)`.
* **Dampak:** Data `nama` dan `jumlah` tersimpan terbalik di dalam database teks. Hal ini menyebabkan inkonsistensi saat membaca data.

**2. Duplikasi Fungsi di View.py**
Fungsi `delete_console()` ditulis sebanyak dua kali secara berurutan di dalam `View.py`. Python akan mengeksekusi dan menggunakan fungsi yang terakhir didefinisikan. Fungsi pertama mengekstrak nama di `data_break[2]` dan jumlah di `data_break[3]`, sedangkan fungsi kedua sebaliknya. Duplikasi ini membuat kode kotor dan membingungkan. Anda hanya perlu menyimpan satu fungsi `delete_console()` yang benar.

**3. Format String dan Padding yang Redundan**
Di dalam `Operasi.py` (fungsi `create`, `update`, dan `create_first_data`), terdapat logika untuk memanjangkan nama dengan spasi:
`data["nama"] = nama + Database.TEMPLATE["nama"][len(nama):]`
Namun pada baris berikutnya, data tersebut langsung dibersihkan kembali saat ditulis ke database menggunakan `.strip()`:
`data_str = f'{data["pk"]},{data["date_add"]},{data["nama"].strip()},...`
Logika padding variabel template `255 * " "` menjadi sama sekali tidak berguna karena otomatis dihapus oleh `strip()`. Anda dapat langsung menggunakan variabel `nama` tanpa mencocokkannya ke `TEMPLATE["nama"]`.

**4. Penanganan Error (Error Handling) Parsing Angka**
Pada file `View.py` di fungsi `read_console`, terdapat logika berikut:
```python
try:
    jumlah = int(jumlah_str)
    jumlah_str = f"{jumlah:,}"
except ValueError:
    jumlah_str = jumlah_str
```
Jika melihat `data_transaksi.txt`, ada input seperti `1.000.000`. Jika string `1.000.000` dimasukkan ke dalam `int()`, program akan selalu menghasilkan `ValueError` karena Python tidak dapat mem-parsing titik sebagai bagian dari integer default. Hal ini tidak membuat program berhenti berkat `except`, namun fitur format angka (pemisah ribuan koma) yang ingin Anda capai tidak akan berjalan jika data sudah mengandung titik atau koma dari input manual. Disarankan untuk menghapus karakter non-digit terlebih dahulu sebelum konversi.