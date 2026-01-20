from . import Operasi

def delete_console():
    read_console()
    while True:
        print("Silahkan pilih nomor transaksi yang akan dihapus")
        no_transaksi = int(input("Nomor Transaksi: "))
        data_transaksi = Operasi.read(index=no_transaksi)

        if data_transaksi:
            data_break = data_transaksi.split(',')
            if len(data_break) != 5:
                print("Data tidak valid, coba lagi.")
                continue

            pk = data_break[0]
            date_add = data_break[1]
            nama = data_break[2]
            jumlah = data_break[3]
            jenis = data_break[4].strip()

            print("\n" + "="*100)
            print("Data yang ingin Anda hapus:")
            print(f"1. Nama\t\t: {nama}")
            print(f"2. Jumlah\t: {jumlah}")
            print(f"3. Jenis\t: {jenis}")
            print(f"4. Tanggal\t: {date_add}")
            is_done = input("Apakah Anda yakin (y/n)? ")
            if is_done.lower() == "y":
                Operasi.delete(no_transaksi)
                break
        else:
            print("Nomor tidak valid, silahkan masukkan lagi")

    print("Data berhasil dihapus")

def delete_console():
    read_console()
    while True:
        print("Silahkan pilih nomor transaksi yang akan dihapus")
        no_transaksi = int(input("Nomor Transaksi: "))
        data_transaksi = Operasi.read(index=no_transaksi)

        if data_transaksi:
            data_break = data_transaksi.split(',')
            if len(data_break) != 5:
                print("Data tidak valid, coba lagi.")
                continue

            pk = data_break[0]
            date_add = data_break[1]
            jumlah = data_break[2]
            nama = data_break[3]
            jenis = data_break[4].strip()

            print("\n" + "="*100)
            print("Data yang ingin Anda hapus:")
            print(f"1. Nama\t\t: {nama}")
            print(f"2. Jumlah\t: {jumlah}")
            print(f"3. Jenis\t: {jenis}")
            print(f"4. Tanggal\t: {date_add}")
            is_done = input("Apakah Anda yakin (y/n)? ")
            if is_done.lower() == "y":
                Operasi.delete(no_transaksi)
                break
        else:
            print("Nomor tidak valid, silahkan masukkan lagi")

    print("Data berhasil dihapus")

def update_console():
    read_console()
    while True:
        print("Silahkan pilih nomor transaksi yang akan di-update")
        try:
            no_transaksi = int(input("Nomor Transaksi: "))
        except ValueError:
            print("Masukan nomor transaksi yang valid.")
            continue

        data_transaksi = Operasi.read(index=no_transaksi)

        if data_transaksi:
            data_break = data_transaksi.split(',')
            if len(data_break) != 5:
                print("Data tidak valid, coba lagi.")
                continue
            break
        else:
            print("Nomor tidak valid, silahkan masukan lagi")
    
    pk = data_break[0]
    date_add = data_break[1]
    jumlah_str = data_break[2]
    nama = data_break[3]
    jenis = data_break[4].strip()

    while True:
        # Data yang ingin di-update
        print("\n" + "=" * 100)
        print("Silahkan pilih data apa yang ingin Anda ubah")
        print(f"1. Nama\t\t: {nama}")
        print(f"2. Jumlah\t: {jumlah_str}")
        print(f"3. Jenis\t: {jenis}")

        # Memilih mode untuk update
        user_option = input("Pilih data [1,2,3]: ")
        print("\n" + "=" * 100)
        match user_option:
            case "1": 
                nama_input = input("Nama\t: ")
                if nama_input.strip():
                    nama = nama_input
                else:
                    print("Nama tidak boleh kosong.")
            case "2": 
                jumlah_str = input("Jumlah\t: ")
            case "3": 
                while True:
                    jenis_input = input("Jenis (transfer/penarikan): ").strip().lower()
                    if jenis_input in ["transfer", "penarikan"]:
                        jenis = jenis_input
                        break
                    else:
                        print("Jenis harus 'transfer' atau 'penarikan', silahkan masukan lagi.")
            case _: 
                print("Indeks tidak valid, coba lagi")

        print("Data baru Anda")
        print(f"1. Nama\t\t: {nama}")
        print(f"2. Jumlah\t: {jumlah_str}")
        print(f"3. Jenis\t: {jenis}")
        is_done = input("Apakah data sudah sesuai (y/n)? ")
        if is_done.lower() == "y":
            break
    
    Operasi.update(no_transaksi, pk, date_add, jumlah_str, nama, jenis)

def create_console():
    print("\n\n" + "=" * 100)
    print("Silahkan tambah data transaksi\n")
    nama = input("Nama\t: ")
    jumlah = input("Jumlah\t: ")
    while True:
        jenis = input("Jenis (transfer/penarikan): ").strip().lower()
        if jenis in ["transfer", "penarikan"]:
            break
        else:
            print("Jenis harus 'transfer' atau 'penarikan', silahkan masukan lagi.")
    
    Operasi.create(jumlah, nama, jenis)
    print("\nBerikut adalah data baru anda")
    read_console()

def read_console():
    data_file = Operasi.read()
    
    index = "No"
    nama = "Nama"
    jumlah = "Jumlah"
    jenis = "Jenis"
    date_add = "Tanggal"

    print("\n" + "=" * 100)
    print(f"{index:4} | {nama:30} | {jumlah:15} | {jenis:15} | {date_add:20}")
    print("-" * 100)
    
    for index, data in enumerate(data_file):
        data_break = data.split(',')
        
        if len(data_break) != 5:
            continue

        pk = data_break[0]
        date_add = data_break[1]
        jumlah_str = data_break[3]
        jenis = data_break[4].strip()
        nama = data_break[2]

        try:
            jumlah = int(jumlah_str)
            jumlah_str = f"{jumlah:,}"
        except ValueError:
            jumlah_str = jumlah_str

        print(f"{index + 1:4} | {jumlah_str:30} | {nama:15} | {jenis:15} | {date_add:20}")

    print("=" * 100 + "\n")