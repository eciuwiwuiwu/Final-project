from datetime import datetime
from smartstudyplanner import SmartStudyPlanner, Task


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

            try:
                deadline = input("Deadline (YYYY-MM-DD): ")
                datetime.strptime(deadline, "%Y-%m-%d")
            except ValueError:
                print("Format tanggal salah")
                continue

            kesulitan = input("Kesulitan (Easy/Medium/Hard): ").capitalize()
            if kesulitan not in ["Easy", "Medium", "Hard"]:
                print("Kesulitan harus Easy, Medium, atau Hard")
                continue

            try:
                durasi = float(input("Estimasi durasi (jam): "))
                if durasi <= 0:
                    raise ValueError
            except ValueError:
                print("Durasi tidak valid")
                continue

            planner.add_task(Task(nama, matkul, deadline, kesulitan, durasi))
            planner.save_data()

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


def menu():
    planner = SmartStudyPlanner()
    while True:
        print("")
        print("===== SMART STUDY PLANNER =====")
        print("1. Dashboard")
        print("2. My Tasks")
        print("3. Smart Priority")
        print("4. Study Schedule")
        print("5. Progress Tracker")

        in_user = input("Pilih menu (1-5, 0 untuk keluar): ")

        if in_user == "1":
            planner.dashboard()

        elif in_user == "2":
            menu_tasks(planner)

        elif in_user == "3":
            planner.display_priority()

        elif in_user == "4":
            menu_schedule(planner)

        elif in_user == "5":
            planner.display_progress()

        elif in_user == "0":
            planner.save_data()
            print("Data tersimpan. Sampai jumpa!")
            break

        else:
            print("Pilihan tidak ada")


if __name__ == '__main__':
    menu()
