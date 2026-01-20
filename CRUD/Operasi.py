from time import time
from . import Database
from .Util import random_string
import time
import os

def delete(no_transaksi):
    try:
        with open(Database.DB_NAME, 'r') as file:
            lines = file.readlines()
            if no_transaksi > len(lines) or no_transaksi < 1:
                print("Nomor transaksi tidak valid")
                return
            del lines[no_transaksi - 1]
        
        with open("data_temp.txt", 'w', encoding="utf-8") as temp_file:
            temp_file.writelines(lines)
        
        os.replace("data_temp.txt", Database.DB_NAME)
    except Exception as e:
        print(f"Database error: {e}")

def update(no_transaksi, pk, date_add, nama, jumlah, jenis):
    data = Database.TEMPLATE.copy()

    data["pk"] = pk
    data["date_add"] = date_add
    data["nama"] = nama + Database.TEMPLATE["nama"][len(nama):]
    data["jumlah"] = str(jumlah)
    data["jenis"] = jenis

    data_str = f'{data["pk"]},{data["date_add"]},{data["nama"].strip()},{data["jumlah"]},{data["jenis"]}\n'
    
    try:
        with open(Database.DB_NAME, 'r+', encoding="utf-8") as file:
            lines = file.readlines()
            if no_transaksi > len(lines) or no_transaksi < 1:
                print("Nomor transaksi tidak valid")
                return
            lines[no_transaksi - 1] = data_str
            file.seek(0)
            file.writelines(lines)
            file.truncate()
    except Exception as e:
        print(f"Error dalam update data: {e}")

def create(nama, jumlah, jenis):
    data = Database.TEMPLATE.copy()

    data["pk"] = random_string(6)
    data["date_add"] = time.strftime("%Y-%m-%d-%H-%M-%S%z", time.gmtime())
    data["nama"] = nama + Database.TEMPLATE["nama"][len(nama):]
    data["jumlah"] = str(jumlah)
    data["jenis"] = jenis

    data_str = f'{data["pk"]},{data["date_add"]},{data["nama"].strip()},{data["jumlah"]},{data["jenis"]}\n'
    
    try:
        with open(Database.DB_NAME, 'a', encoding="utf-8") as file:
            file.write(data_str)
    except Exception as e:
        print(f"Data sulit ditambahkan: {e}")

def create_first_data():
    nama = input("Nama\t\t: ")
    while True:
        try:
            jumlah = int(input("Jumlah\t\t: "))
            break
        except ValueError:
            print("Jumlah harus angka, silahkan masukan jumlah lagi.")

    jenis = ""
    while jenis not in ["transfer", "penarikan"]:
        jenis = input("Jenis (transfer/penarikan): ").strip().lower()
        if jenis not in ["transfer", "penarikan"]:
            print("Jenis harus 'transfer' atau 'penarikan', silahkan masukan lagi.")

    data = Database.TEMPLATE.copy()

    data["pk"] = random_string(6)
    data["date_add"] = time.strftime("%Y-%m-%d-%H-%M-%S%z", time.gmtime())
    data["nama"] = nama + Database.TEMPLATE["nama"][len(nama):]
    data["jumlah"] = str(jumlah)
    data["jenis"] = jenis

    data_str = f'{data["pk"]},{data["date_add"]},{data["nama"].strip()},{data["jumlah"]},{data["jenis"]}\n'
    print(data_str)
    try:
        with open(Database.DB_NAME, 'w', encoding="utf-8") as file:
            file.write(data_str)
    except Exception as e:
        print(f"Udah lah Gagal: {e}")

def read(**kwargs):
    try:
        with open(Database.DB_NAME, 'r') as file:
            content = file.readlines()
            jumlah_transaksi = len(content)
            if "index" in kwargs:
                index_transaksi = kwargs["index"] - 1
                if index_transaksi < 0 or index_transaksi >= jumlah_transaksi:
                    return False
                else:
                    return content[index_transaksi]
            else:
                return content
    except Exception as e:
        print(f"Membaca database error: {e}")
        return False