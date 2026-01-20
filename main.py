import os
import CRUD as CRUD

def clear_screen():
    sistem_operasi = os.name
    if sistem_operasi == "posix":
        os.system("clear")
    elif sistem_operasi == "nt":
        os.system("cls")

def main_menu():
    clear_screen()
    print("="*39)
    print("| KELOMPOK 6                          |\n| 1. Cinta Auliya Ramadini (4)        |\n| 2. Hilmi Adhyandra Hamzah (10)      |\n| 3. Muhammad Dwi Pitra (18)          |\n| 4. Risma Rahayu (26)                |\n| 5. Romeero Nayotama Ramadhan (29)   |")
    print("="*39)

    print("\nSELAMAT DATANG DI PROGRAM")
    print("DATABASE BANK SENTRAL")
    print("=========================")
    print("1. Lihat History Tranksaksi Data dalam Bank (Read)")
    print("2. Tambahkan Data Aktifitas Bank Baru (Create)")
    print("3. Perbaiki Data History Tranksaksi Bank (Update)")
    print("4. Hapus Data History Tranksaksi dalam Bank (Delete)")
    print("5. Keluar Program Bank Sentral\n")

def get_user_option():
    while True:
        user_option = input("Masukan opsi: ")
        if user_option in ["1", "2", "3", "4", "5"]:
            return user_option
        else:
            print("Opsi tidak valid, silakan masukan angka 1-5.")

if __name__ == "__main__":
    CRUD.init_console()

    while True:
        main_menu()
        user_option = get_user_option()

        match user_option:
            case "1": CRUD.read_console()
            case "2": CRUD.create_console()
            case "3": CRUD.update_console()
            case "4": CRUD.delete_console()
            case "5": 
                print("Program Bank Sentral Berakhir, Terima Kasih Telah Berkunjung.")
                break

        input("Tekan Enter untuk melanjutkan...")