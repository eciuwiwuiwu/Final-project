from datetime import datetime

def menu_tasks(planner):
    while True:
        print("")
        print("===== MY TASKS =====")
        print("1. Add New Task")
        print("2. Search Task")
        print("3. Complete Task")
        print("0. Kembali")

        in_user = input(">>>>")

        if in_user == "1":
            nama = input("Nama tugas: ")
            matkul = input("Mata kuliah: ")
            if len(nama) == 0 or len(matkul) == 0:
                print("Nama tugas dan mata kuliah gabole kosong")
                continue

            kesulitan = input("Kesulitan (Easy/Medium/Hard): ").capitalize()
            if kesulitan not in ["Easy", "Medium", "Hard"]:
                print("Kesulitan harus Easy, Medium, atau Hard")
                continue

        elif in_user == "2":
            keyword = input("Cari tugas / mata kuliah (kosongkan untuk semua): ")
            hasil = planner.search_task(keyword)
            if len(hasil) == 0:
                print("Tugas tidak ditemukan")
            else:
                for t in hasil:
                    print(t)

        elif in_user == "3":
            planner.display_tasks()
            nama = input("Nama tugas yang selesai: ")
            planner.complete_task(nama)
            planner.save_data()

        elif in_user == "0":
            break

        else:
            print("Pilihan tidak ada")


def menu_schedule(planner):
    while True:
        print("")
        print("===== STUDY SCHEDULE =====")
        print("1. Add Study Schedule")
        print("2. View Study Schedule")
        print("0. Kembali")

        in_user = input(">>>>")

        if in_user == "1":
            hari = input("Hari: ")
            jam = input("Jam (contoh 19.00-21.00): ")
            kegiatan = input("Kegiatan: ")
            if len(hari) == 0 or len(jam) == 0 or len(kegiatan) == 0:
                print("Input gabole kosong")
            else:
                planner.add_schedule(hari, jam, kegiatan)
                planner.save_data()

        elif in_user == "2":
            planner.display_schedule()

        elif in_user == "0":
            break

        else:
            print("Pilihan tidak ada")