from . import Operasi

DB_NAME = "data_transaksi.txt"
TEMPLATE = {
    "pk": "XXXXXX",
    "date_add": "yyyy-mm-dd",
    "nama": 255 * " ",
    "jumlah": 255 * " ",
    "tipe": "transfer/penarikan"
}

def init_console():
    try:
        with open(DB_NAME, "r") as file:
            print("Database tersedia, init done!")
    except FileNotFoundError:
        print("Database tidak ditemukan, silahkan membuat database baru")
        Operasi.create_first_data()