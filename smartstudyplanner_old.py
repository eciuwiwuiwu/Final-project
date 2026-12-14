import json
from datetime import datetime


class Task:
    def __init__(self, nama, matkul, deadline, kesulitan, durasi, selesai=False):
        self.nama = nama
        self.matkul = matkul
        self.deadline = deadline        # format YYYY-MM-DD
        self.kesulitan = kesulitan      # Easy / Medium / Hard
        self.durasi = durasi            # estimasi jam
        self.selesai = selesai

    def sisa_hari(self):
        tgl = datetime.strptime(self.deadline, "%Y-%m-%d").date()
        return (tgl - datetime.now().date()).days

    def hitung_skor(self):
        skor = 0
        hari = self.sisa_hari()

        # 1. Deadline
        if hari <= 1:
            skor += 50
        elif hari <= 3:
            skor += 35
        elif hari <= 7:
            skor += 20
        else:
            skor += 10

        # 2. Difficulty
        if self.kesulitan == "Hard":
            skor += 30
        elif self.kesulitan == "Medium":
            skor += 20
        else:
            skor += 10

        # 3. Estimated duration
        if self.durasi > 4:
            skor += 20
        elif self.durasi >= 2:
            skor += 15
        else:
            skor += 10

        return skor

    def level_prioritas(self):
        skor = self.hitung_skor()
        if skor >= 70:
            return "High"
        elif skor >= 40:
            return "Medium"
        else:
            return "Low"

    def to_dict(self):
        return {
            "nama": self.nama,
            "matkul": self.matkul,
            "deadline": self.deadline,
            "kesulitan": self.kesulitan,
            "durasi": self.durasi,
            "selesai": self.selesai
        }

    def __str__(self):
        status = "Selesai" if self.selesai else "Belum"
        return f"{self.nama} | {self.matkul} | {self.deadline} | {self.kesulitan} | {self.durasi} jam | {status}"


class StudyPlanner:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)
        print(f"Tugas {task.nama} berhasil ditambahkan")

    def display_tasks(self):
        if len(self.tasks) == 0:
            print("Belum ada tugas")
            return
        for i in range(len(self.tasks)):
            print(f"{i + 1}. {self.tasks[i]}")

    # Linear Search: cari berdasarkan nama tugas atau mata kuliah
    def search_task(self, keyword):
        keyword = keyword.lower()
        hasil = []
        for task in self.tasks:
            if keyword in task.nama.lower() or keyword in task.matkul.lower():
                hasil.append(task)
        return hasil

    def complete_task(self, nama):
        for task in self.tasks:
            if task.nama.lower() == nama.lower() and not task.selesai:
                task.selesai = True
                print(f"Tugas {task.nama} berhasil diselesaikan")
                return
        print("Tugas tidak ditemukan atau sudah selesai")

    # Selection Sort: skor tertinggi ke terendah
    def sort_by_priority(self):
        data = [t for t in self.tasks if not t.selesai]
        n = len(data)
        for i in range(n):
            max_idx = i
            for j in range(i + 1, n):
                if data[j].hitung_skor() > data[max_idx].hitung_skor():
                    max_idx = j
            data[i], data[max_idx] = data[max_idx], data[i]
        return data


class SmartStudyPlanner(StudyPlanner):
    def __init__(self, filename="planner_data.json"):
        super().__init__()
        self.filename = filename
        self.schedules = []
        self.load_data()

    # ---------- File Handling ----------
    def save_data(self):
        data = {
            "tasks": [t.to_dict() for t in self.tasks],
            "schedules": self.schedules
        }
        try:
            with open(self.filename, "w") as f:
                json.dump(data, f, indent=4)
        except OSError:
            print("Gagal menyimpan data")

    def load_data(self):
        try:
            with open(self.filename, "r") as f:
                data = json.load(f)
            for d in data["tasks"]:
                self.tasks.append(Task(d["nama"], d["matkul"], d["deadline"],
                                       d["kesulitan"], d["durasi"], d["selesai"]))
            self.schedules = data["schedules"]
        except FileNotFoundError:
            pass
        except (json.JSONDecodeError, KeyError):
            print("File data rusak, mulai dari data kosong")

    # ---------- Dashboard ----------
    def dashboard(self):
        total = len(self.tasks)
        selesai = len([t for t in self.tasks if t.selesai])
        pending = total - selesai

        print("===== DASHBOARD =====")
        print(f"Total tugas   : {total}")
        print(f"Tugas selesai : {selesai}")
        print(f"Tugas pending : {pending}")

        print("")
        print("Gambaran aktivitas:")
        if pending == 0:
            print("- Tidak ada tugas yang sedang dikerjakan")
        else:
            # deadline terdekat (cari manual)
            terdekat = None
            for t in self.tasks:
                if not t.selesai:
                    if terdekat is None or t.sisa_hari() < terdekat.sisa_hari():
                        terdekat = t
            hari = terdekat.sisa_hari()
            if hari < 0:
                ket = f"terlambat {abs(hari)} hari"
            elif hari == 0:
                ket = "hari ini"
            else:
                ket = f"{hari} hari lagi"
            print(f"- Deadline terdekat : {terdekat.nama} ({ket})")

            urut = self.sort_by_priority()
            print(f"- Prioritas utama   : {urut[0].nama} (skor {urut[0].hitung_skor()}, {urut[0].level_prioritas()})")

            jumlah_high = len([t for t in urut if t.level_prioritas() == "High"])
            print(f"- Tugas prioritas High: {jumlah_high}")
        print(f"- Jadwal belajar    : {len(self.schedules)} sesi")

    # ---------- Smart Priority ----------
    def display_priority(self):
        urut = self.sort_by_priority()
        if len(urut) == 0:
            print("Tidak ada tugas yang belum selesai")
            return
        print("===== SMART PRIORITY =====")
        for i in range(len(urut)):
            t = urut[i]
            print(f"{i + 1}. {t.nama} ({t.matkul}) - skor {t.hitung_skor()} - {t.level_prioritas()}")

    # ---------- Study Schedule ----------
    def add_schedule(self, hari, jam, kegiatan):
        self.schedules.append({"hari": hari, "jam": jam, "kegiatan": kegiatan})
        print(f"Jadwal {kegiatan} berhasil ditambahkan")

    def display_schedule(self):
        if len(self.schedules) == 0:
            print("Belum ada jadwal belajar")
            return
        for i in range(len(self.schedules)):
            s = self.schedules[i]
            print(f"{i + 1}. {s['hari']} | {s['jam']} | {s['kegiatan']}")

    # ---------- Progress Tracker ----------
    def display_progress(self):
        total = len(self.tasks)
        if total == 0:
            print("Belum ada tugas")
            return
        selesai = len([t for t in self.tasks if t.selesai])
        persen = selesai / total * 100
        bar = "#" * int(persen // 10) + "-" * (10 - int(persen // 10))
        print("===== PROGRESS TRACKER =====")
        print(f"[{bar}] {persen:.0f}% ({selesai}/{total} tugas selesai)")
