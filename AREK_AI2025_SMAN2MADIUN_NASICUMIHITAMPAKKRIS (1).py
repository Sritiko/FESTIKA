# FOCUS STUDY PLANNER
import json
import os
import random

# XP
def init_xp(profil):
    if "xp" not in profil:
        profil["xp"] = 0
    if "level" not in profil:
        profil["level"] = 1


def hitung_xp_harian(jadwal_harian):
    total = 0
    for mapel, jam in jadwal_harian.items():
        jam_float = to_float(jam)
        total += jam_float * 10
        # Bonus XP 30%
        if random.random() < 0.3:
            total += 5
    return int(total)


def tentukan_level(total_xp):
    level = 1
    xp_need = 50
    while total_xp >= xp_need:
        total_xp -= xp_need
        level += 1
        xp_need += 25
    return level


def update_xp(profil, jadwal_harian):
    xp_today = hitung_xp_harian(jadwal_harian)
    profil["xp"] += xp_today
    profil["level"] = tentukan_level(profil["xp"])
    return xp_today


NAMA_FILE_DATA = 'data_focus_study_planner.json'
NAMA_FILE_LAST_USER = 'last_user.json'

# FUNGSI

def bersihkan_layar():
    os.system('cls' if os.name == 'nt' else 'clear')

def jeda():
    input('Tekan Enter untuk lanjut...')

def to_float(x, default=0.0):
    try:
        return float(x)
    except (TypeError, ValueError):
        try:
            return float(default)
        except:
            return 0.0


#  DATA PENGGUNA AKUN
def muat_profil():
    if not os.path.exists(NAMA_FILE_DATA):
        return {}
    try:
        with open(NAMA_FILE_DATA, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return {}

def simpan_profil(daftar_pengguna):
    try:
        with open(NAMA_FILE_DATA, 'w', encoding='utf-8') as f:
            json.dump(daftar_pengguna, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print("❌ Gagal menyimpan data:", e)

def simpan_last_user(username):
    try:
        with open(NAMA_FILE_LAST_USER, 'w', encoding='utf-8') as f:
            json.dump({"last_user": username}, f)
    except:
        pass

def muat_last_user():
    if not os.path.exists(NAMA_FILE_LAST_USER):
        return None
    try:
        with open(NAMA_FILE_LAST_USER, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get("last_user")
    except:
        return None


def main():
    daftar_pengguna = muat_profil()
    last_user = muat_last_user() 

    if last_user and last_user in daftar_pengguna:
        print(f" Selamat datang kembali, {last_user}! Ingin login sebagai ini? (y/n)")
        pilih = input()
        if pilih == 'y':
            hasil = menu_setelah_login(last_user, daftar_pengguna)
            if hasil == 'ganti':
                pass  
            return 


    while True:
        bersihkan_layar()
        print(f"=== FOCUS STUDY PLANNER (LOGIN) ===")
        print("1️⃣ Login")
        print("2️⃣ Register")
        print("3️⃣ Lihat semua akun")
        print("4️⃣ Keluar")
        pilih = input("Pilih: ").strip()
        if pilih == "1":
            user = login_account(daftar_pengguna)
            if user:
                hasil = menu_setelah_login(user, daftar_pengguna)
                if hasil == 'ganti':
                    continue
        elif pilih == "2":
            register_account(daftar_pengguna)
        elif pilih == "3":
            tampilkan_semua_akun(daftar_pengguna)
        elif pilih == "4":
            print("Keluar aplikasi...")
            break
        else:
            print("❌ Pilihan tidak valid")
            jeda()

def tampilkan_semua_akun(daftar_pengguna):
    bersihkan_layar()
    print(f"=== AKUN TERDAFTAR ===")
    if not daftar_pengguna:
        print("❌ Belum ada akun yang terdaftar.")
    else:
        for i, username in enumerate(daftar_pengguna.keys(), 1):
            print(f"{i}) {username}")
    jeda()
    
#  (LOGIN / REGISTER)
def register_account(daftar_pengguna):
    bersihkan_layar()
    print (f"=== REGISTER AKUN BARU ===")
    username = input("Buat username (wajib huruf kecil): ")
    if not username:
        print("❌ Username tidak boleh kosong.")
        jeda()
        return None
    if username in daftar_pengguna:
        print("✅ Username sudah terdaftar.")
        jeda()
        return None
    password = input("Buat password: ")
    if not password:
        print("❌ Password tidak boleh kosong.")
        jeda()
        return None

    daftar_pengguna[username] = {
        'password': password,
        'profile': None
    }
    simpan_profil(daftar_pengguna)
    print("✅ Akun berhasil dibuat. Silakan login.")
    jeda()
    return None

def login_account(daftar_pengguna):
    bersihkan_layar()
    print(f"=== LOGIN ===")
    username = input("Username: ")
    if username not in daftar_pengguna:
        print("❌ Akun tidak ditemukan.")
        jeda()
        return None
    password = input("Password: ").strip()
    if daftar_pengguna[username].get('password') == password:
        print(f"✅ Login berhasil. Selamat datang, {username}!")
        simpan_last_user(username)
        jeda()
        return username

def ganti_akun(daftar_pengguna):
    bersihkan_layar()
    print(f"=== GANTI AKUN ===")
    
    if not daftar_pengguna:
        print("❌ Belum ada akun yang terdaftar.")
        jeda()
        return None

    # tampilkan semua akun
    kunci_list = list(daftar_pengguna.keys())
    for i, user in enumerate(kunci_list, 1):
        print(f"{i}) {user}")
    
    pilih = input("Pilih nomor akun: ").strip()
    if not pilih.isdigit() or not (1 <= int(pilih) <= len(kunci_list)):
        print("❌ Pilihan tidak valid.")
        jeda()
        return None

    username_baru = kunci_list[int(pilih)-1]
    simpan_last_user(username_baru)
    print(f"😃 Berhasil beralih ke akun, jalankan kembali untuk login: {username_baru}")
    jeda()
    return username_baru

# KUIS GAYA BELAJAR & PENGUMPULAN PROFIL 
def kuis_gaya_belajar():
    bersihkan_layar()
    print(f"=== KUIS MENENTUKAN GAYA BELAJAR ===")
    print("Jawab dengan memilih A / B / C.\n")

    pertanyaan = [
        ("Saat belajar, aku lebih suka:",
         "A. Melihat gambar, diagram, warna",
         "B. Mendengarkan penjelasan",
         "C. Membuat praktek langsung"),

        ("Ketika mengingat sesuatu, aku:",
         "A. Membayangkan bentuk/warna",
         "B. Mengulangnya dalam hati",
         "C. Mengingat sensasi atau gerakan"),

        ("Guru yang enak bagiku adalah yang:",
         "A. Banyak pakai slide/gambar",
         "B. Suaranya jelas & sering menjelaskan",
         "C. Sering memberi latihan langsung"),

        ("Saat belajar sendiri, aku:",
         "A. Membuat mindmap/highlight",
         "B. Membaca keras-keras/rekaman",
         "C. Jalan-jalan atau sambil bergerak"),

        ("Saat mencatat:",
         "A. Bikin catatan rapi & penuh warna",
         "B. Menulis poin penting sambil mendengarkan",
         "C. Suka catatan singkat lalu langsung latihan"),
    ]

    skor = {"Visual": 0, "Auditori": 0, "Kinestetik": 0}

    for p in pertanyaan:
        print(p[0])
        print(p[1])
        print(p[2])
        print(p[3])
        jawab = input("Jawaban (A/B/C): ")

        while jawab.upper() not in ["A", "B", "C"]:
            print("❌ Pilih hanya A/B/C.")
            jawab = input("Jawaban (A/B/C): ")

        if jawab.upper() == "A":
            skor["Visual"] += 1
        elif jawab.upper() == "B":
            skor["Auditori"] += 1
        elif jawab.upper() == "C":
            skor["Kinestetik"] += 1

        print()

    return skor

def kumpulkan_data_pengguna():
    bersihkan_layar()
    print(f"=== INFO PROFIL DAN KEBIASAAN BELAJAR ===")
    print("Selain kelas, umur dan cita-cita, JANGAN DIKOSONGKAN!")
    nama = input("1️⃣ Masukkan nama Anda (wajib diisi): ")
    kelas = input("2️⃣ Masukkan kelas Anda (boleh dikosongkan): ")
    umur = input("3️⃣ Masukkan umur Anda (boleh dikosongkan): ")

    waktu_pref = input("4️⃣ Waktu terbaik untuk belajar (pagi/siang/malam/sore/dini hari): ")
    while waktu_pref not in ['pagi', 'siang', 'malam', 'sore', 'dini hari']:
        print("❌ Masukkan salah. Pilih: pagi/siang/malam/sore/dini hari")
        waktu_pref = input("4️⃣ Waktu terbaik untuk belajar: ")

    cita_cita = input("5️⃣ Apa cita-cita Anda? (boleh dikosongkan): ")

    # AKTIVITAS HARIAN
    print(f"{'=== AKTIVITAS HARIAN ===':^60}")
    jam_tidur = input("💤 Kamu tidur berapa jam?: ")
    while not jam_tidur.strip():   
        print("⚠️ Wajib diisi!")
        jam_tidur = input("💤 Kamu tidur berapa jam?: ")
    jam_tidur = float(jam_tidur)


    jam_belajar = input("📙 Kamu sehari belajar berapa jam?: ")
    while not jam_belajar.strip():   
        print("⚠️ Wajib diisi!")
        jam_belajar = input("📙 Kamu sehari belajar berapa jam?: ")
    jam_belajar = float(jam_belajar)


    jam_bermain = input("🎪 Kamu sehari main berapa jam?: ")
    while not jam_bermain.strip():   
        print("⚠️ Wajib diisi!")
        jam_bermain = input("🎪 Kamu sehari main berapa jam?: ")
    jam_bermain = float(jam_bermain)


    jam_sekolah = input("🏫 Kamu sekolah berapa jam?: ")
    while not jam_sekolah.strip():   
        print("⚠️ Wajib diisi!")
        jam_sekolah = input("🏫 Kamu sekolah berapa jam?: ")
    jam_sekolah = float(jam_sekolah)

    # MATA PELAJARAN
    mata_pelajaran = {}
    print(f"=== MATA PELAJARAN DAN PRIORITAS ===")
    while True:
        nama_mapel = input("📔 Nama mata pelajaran (ketik 'selesai' untuk berhenti): ")
        if nama_mapel.lower() in ['selesai', 'Selesai', 'SELESAI']:
            break
        if not nama_mapel:
            continue
        nilai = to_float(input(f"📊 Nilai terakhir {nama_mapel}: "))
        while True:
            prioritas = input(f"🤔 Prioritas {nama_mapel} (tinggi/sedang/rendah): ")
            if prioritas in ['tinggi', 'Tinggi', 'TINGGI', 'sedang', 'Sedang', 'SEDANG', 'rendah', 'Rendah', 'RENDAH']:
                break
            print("❌ Masukkan salah. Pilih: tinggi/sedang/rendah")
        nilai = max(0, min(100, nilai))
        mata_pelajaran[nama_mapel] = {'nilai': nilai, 'prioritas': prioritas}

    # GAYA BELAJAR (boleh dikosongkan, TAPI ADA QUIZ)
    gaya = input("🤔 Gaya belajar yang cocok (visual/auditori/kinestetik) — boleh dikosongkan: ")
    bukan_gaya = input("🧐 Gaya belajar yang tidak cocok — boleh dikosongkan: ")

    valid = ["visual", "Visual", "VISUAL", "auditori", "Auditori", "AUDITORI", "Kinestetik", "kinestetik", "KINESTETIK"]
    if gaya == "" and bukan_gaya == "":
        print("📌 Anda tidak mengisi gaya belajar. Mari tentukan dengan kuis!")
        jeda()
        hasil_skor = kuis_gaya_belajar()
        gaya = max(hasil_skor, key=hasil_skor.get)
        bukan_gaya = min(hasil_skor, key=hasil_skor.get)
        print(f"🎯 Gaya belajar cocok: {gaya}")
        print(f"🚫 Gaya belajar tidak cocok: {bukan_gaya}")
        jeda()
    else:
        if gaya != "":
            while gaya not in valid:
                print("❌ Pilih: Visual / Auditori / Kinestetik")
                gaya = input("🤔 Gaya belajar yang cocok: ")
        if bukan_gaya != "":
            while bukan_gaya not in valid:
                print("❌ Pilih: Visual / Auditori / Kinestetik")
                bukan_gaya = input("🧐 Gaya belajar yang tidak cocok: ")

    profil = {
        'nama': nama,
        'kelas': kelas if kelas else None,
        'umur': umur if umur else None,
        'cita_cita': cita_cita if cita_cita else None,
        'waktu_belajar_preferensi': waktu_pref,
        'gaya_belajar': gaya,
        'bukan_gaya_belajar': bukan_gaya,
        'jam_tidur': jam_tidur,
        'jam_belajar': jam_belajar,
        'jam_bermain': jam_bermain,
        'jam_sekolah': jam_sekolah,
        'mata_pelajaran': mata_pelajaran,
        'xp': 0,
        'level': 1,
        'todo': [],
        'notes': []
    }
    return profil


#  HITUNG WAKTU & METRIK 
def hitung_waktu_belajar_harian(profil):
    try:
        jam_tidur = to_float(profil.get('jam_tidur', 0))
        jam_belajar = to_float(profil.get('jam_belajar', 0))
        jam_bermain = to_float(profil.get('jam_bermain',0))
        jam_sekolah = to_float(profil.get('jam_sekolah',0))
        sisa = 24 - (jam_tidur + jam_bermain + jam_sekolah)
        optimal = min(jam_belajar, max(0,sisa))
        pref = profil.get('waktu_belajar_preferensi','').lower()
        bonus = {'pagi':0.5,'siang':0.5,'malam':0.5,'sore':0.25,'dini hari':0.25}
        optimal += bonus.get(pref,0)
        return round(optimal,2)
    except:
        return 0.0


def analisa_peringatan(profil, metrik):
    peringatan = []
    if to_float(profil.get('jam_tidur',8))<7:
        peringatan.append("😴 Solusi kurang tidur: minimal tidur 7 jam/hari.")
    if metrik.get('risiko_burnout',0) >=2:
        peringatan.append("🤯 Solusi risiko burnout tinggi: review beban belajar.")
    if metrik.get('efisiensi_belajar',0)<2:
        peringatan.append("😔 Solusi efisiensi belajar rendah: gunakan metode aktif (latihan soal, retrieval).")
    if metrik.get('mapel_rendah'):
        peringatan.append("🫡  Mata pelajaran perlu perhatian: "+', '.join(metrik['mapel_rendah']))
    return peringatan



# RINGKASAN & EKSPOR
def hitung_metrik(profil, jadwal_mingguan_mapel):
    metrik = {}
    waktu_harian = hitung_waktu_belajar_harian(profil)
    tersedia_mingguan = waktu_harian * 7
    total_jam_mingguan = sum(jadwal_mingguan_mapel.values()) * 7 if jadwal_mingguan_mapel else 0

    risiko = 0
    if to_float(profil.get('jam_tidur',8)) < 7:
        risiko += 1
    mapel = profil.get('mata_pelajaran',{})
    nilai_rendah = [m for m,d in mapel.items() if to_float(d.get('nilai',100)) < 65]
    if len(nilai_rendah) >=2:
        risiko +=1
    potensi = sum(100 - to_float(d.get('nilai',100)) for d in mapel.values()) if mapel else 0
    efisiensi = round((potensi/total_jam_mingguan*10),1) if total_jam_mingguan>0 else 0.0

    metrik['tersedia_mingguan'] = round(tersedia_mingguan,1)
    metrik['risiko_burnout'] = min(risiko,3)
    metrik['efisiensi_belajar'] = efisiensi
    metrik['mapel_rendah'] = [m for m,d in mapel.items() if to_float(d.get('nilai',100))<70]
    return metrik

# RINGKASAN PROFIL
def tampilkan_ringkasan_profil(profil, jadwal_mingguan_mapel, metrik, jadwal):
    bersihkan_layar()
    print(f"=== RINGKASAN STUDY PLAN — {profil.get('nama','User')}")
    print(f"⏰ Jam tersedia/hari: {hitung_waktu_belajar_harian(profil)} jam")
    print(f"☘️ Total jam/mingguan: {metrik['tersedia_mingguan']}")
    print(f"🥊 Efisiensi belajar: {metrik['efisiensi_belajar']}")
    print(f"😫 Risiko burnout (0-3): {metrik['risiko_burnout']}\n")

    print("🎞️ Jam/mingguan per mapel:")
    for nama,h in jadwal_mingguan_mapel.items():
        nilai = profil.get('mata_pelajaran',{}).get(nama,{}).get('nilai','-')
        print(f"- {nama}: {h} jam | nilai: {nilai}")

    print(f"=== JADWAL HARIAN ===")
    for hari in ['Senin','Selasa','Rabu','Kamis','Jumat','Sabtu','Minggu']:
        line = []
        for m,j in jadwal.get(hari,{}).items():
            line.append(f"{m} {j}j")
        print(f"{hari}: " + (', '.join(line) if line else 'Istirahat'))

    warns = analisa_peringatan(profil, metrik)
    if warns:
        print(f"⚠ Peringatan & Rekomendasi:")
        for w in warns:
            print(" - "+w)
    print()


def buat_jadwal_mingguan(jadwal_mingguan_mapel):
    jadwal = {}
    for hari in ['Senin','Selasa','Rabu','Kamis','Jumat','Sabtu','Minggu']:
        jadwal[hari] = {}
        if hari in ['Sabtu','Minggu']:
            for mapel in jadwal_mingguan_mapel:
                jadwal[hari][mapel] = round(jadwal_mingguan_mapel[mapel]/14, 1)
            jadwal[hari]['sibuk'] = 1
        else:
            for mapel, j in jadwal_mingguan_mapel.items():
                jadwal[hari][mapel] = round(j / 5, 1)
            if random.random() < 0.5:
                jadwal[hari]['Latihan tambahan'] = 0.5
    return jadwal


def buat_jadwal_mingguan_fleksibel_input(jadwal_mingguan_mapel):
    jadwal = {}
    for hari in ['Senin','Selasa','Rabu','Kamis','Jumat','Sabtu','Minggu']:
        jadwal[hari] = {}
        for mapel, j in jadwal_mingguan_mapel.items():
            jadwal[hari][mapel] = round(j/7, 1)
        sibuk = input(f"💡 Masukkan jam sibuk untuk {hari} (0 jika tidak ada): ")
        try:
            sibuk = float(sibuk)
        except:
            sibuk = 0
        if sibuk > 0:
            jadwal[hari]['sibuk'] = sibuk 
    return jadwal


def ekspor_jadwal_belajar(profil, jadwal_mingguan_mapel, jadwal, nama_file=None):
    # Buat nama file otomatis jika tidak diberikan
    if not nama_file:
        aman = profil.get('nama', 'user').replace(' ', '_')
        nama_file = f"studyplan_{aman}.txt"

    lines = []
    lines.append(f"📝 Study Plan: {profil.get('nama', 'User')}")
    lines.append("")
    lines.append("⏰ Jam/mingguan per mapel:")
    for m, h in jadwal_mingguan_mapel.items():
        nilai = profil.get('mata_pelajaran', {}).get(m, {}).get('nilai', '-')
        lines.append(f"- {m}: {h} jam | nilai: {nilai}")
    lines.append("")
    lines.append("🗓️ Jadwal Harian:")
    for hari in ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu', 'Minggu']:
        parts = [f"{m} {j}j" for m, j in jadwal.get(hari, {}).items()]
        lines.append(f"{hari}: " + (', '.join(parts) if parts else 'Istirahat'))
    lines.append("")
    lines.append(f"XP: {profil.get('xp', 0)} | Level: {profil.get('level', 1)}")
    try:
        with open(nama_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))
        print(f"✅ Berhasil mengekspor ke {nama_file}")
        return nama_file
    except Exception as e:
        print("😢 Gagal ekspor:", e)
        return None


# REMINDER & TO-DO
def tampilkan_reminder_user(username, daftar_pengguna):
    bersihkan_layar()
    profil = daftar_pengguna[username].get('profile')
    if not profil:
        print("❌ Belum membuat profil. Buat profil dulu di menu Profil.")
        jeda()
        return

    if "reminder" not in profil:
        profil["reminder"] = []

    while True:
        bersihkan_layar()
        print(f"=== REMINDER & JADWAL")
        
        reminders = profil["reminder"]
        if not reminders:
            print("🧐 Tidak ada reminder. Tambahkan jadwal supaya hidupmu makin teratur!")
        else:
            for i, r in enumerate(reminders, 1):
                status = "🟢" if not r.get("done") else "✔️"
                print(f"{i}) {status} {r['judul']} — {r['tanggal']} {r['waktu']}")

        print(f"=== MENU REMINDER ===")
        print("1️⃣ Tambah reminder 🥰")
        print("2️⃣ Lihat detail 🧐")
        print("3️⃣ Tandai selesai ☑️")
        print("4️⃣ Hapus 🫥")
        print("0️⃣ Kembali")
        pilihan = input("Pilih: ")

        # TAMBAH
        if pilihan == "1":
            judul = input("Judul kegiatan: ")
            tanggal = input("🗓️ Tanggal (DD-MM-YYYY): ")
            waktu = input("🕰️ Waktu (HH:MM): ")
            catatan = input("💡 Catatan tambahan: ")
            if judul and tanggal and waktu:
                reminders.append({
                    "judul": judul,
                    "tanggal": tanggal,
                    "waktu": waktu,
                    "catatan": catatan,
                    "done": False
                })
                print("✨ Reminder ditambahkan!")
                jeda()

        # DETAIL
        elif pilihan == "2":
            idx = input("Nomor reminder: ")
            if idx.isdigit() and 1 <= int(idx) <= len(reminders):
                r = reminders[int(idx)-1]
                bersihkan_layar()
                print("📌 **DETAIL REMINDER**")
                print(f"Judul: {r['judul']}")
                print(f"Tanggal: {r['tanggal']}")
                print(f"Waktu: {r['waktu']}")
                print(f"Catatan: {r['catatan'] if r['catatan'] else '(Tidak ada)'}")
                print(f"Status: {'KEREN! :D Kamu udah selesai 🤩' if r['done'] else 'BELUM SELESAI ‼️ KERJAIN DULU 😡'}")
                jeda()

        # CENTANG
        elif pilihan == "3":
            idx = input("Nomor yang sudah selesai: ")
            if idx.isdigit() and 1 <= int(idx) <= len(reminders):
                reminders[int(idx)-1]["done"] = True
                print("✨ Yay, kamu sudah selesai! ^__^")
                jeda()

        # HAPUS
        elif pilihan == "4":
            idx = input("Nomor reminder yang dihapus: ").strip()
            if idx.isdigit() and 1 <= int(idx) <= len(reminders):
                reminders.pop(int(idx)-1)
                print("🗑️ Reminder dihapus.")
                jeda()

        elif pilihan == "0":
            profil["reminder"] = reminders
            daftar_pengguna[username]["profile"] = profil
            simpan_profil(daftar_pengguna)
            return

        else:
            print("❌ Pilihan tidak valid!")
            jeda()

        profil["reminder"] = reminders
        daftar_pengguna[username]["profile"] = profil
        simpan_profil(daftar_pengguna)


def tampilkan_todolist_user(username, daftar_pengguna):
    profil = daftar_pengguna[username].get('profile')
    if not profil:
        print("❌ Belum membuat profil. Buat profil di menu 'Profil Saya'.")
        jeda()
        return
    while True:
        bersihkan_layar()
        print(f"🪸 TO-DO LIST {profil.get('nama','User')} ===")
        todo = profil.get('todo',[])
        if not todo:
            print("(🤔 Belum ada to-do list)")
        else:
            for i,item in enumerate(todo,1):
                status = "✓" if item.get('done') else "✗"
                print(f"{i}) [{status}] {item.get('task','(kosong)')}")
        print("\n📚 Menu:")
        print("1️⃣ Tambah")
        print("2️⃣ Centang")
        print("3️⃣ Hapus")
        print("0️⃣ Kembali")
        pilih = input("Pilih: ").strip()
        if pilih=="1":
            t = input("Nama tugas: ").strip()
            if t:
                todo.append({"task":t,"done":False})
        elif pilih=="2":
            idx = input("💚 Nomor tugas yang sudah selesai: ").strip()
            if idx.isdigit() and 1<=int(idx)<=len(todo):
                todo[int(idx)-1]['done'] = True
        elif pilih=="3":
            idx = input("🗑️ Nomor tugas yang dihapus: ").strip()
            if idx.isdigit() and 1<=int(idx)<=len(todo):
                todo.pop(int(idx)-1)
        elif pilih=="0":
            daftar_pengguna[username]['profile']['todo'] = todo
            simpan_profil(daftar_pengguna)
            return
        else:
            print("❌ Pilihan tidak valid")
        daftar_pengguna[username]['profile']['todo'] = todo
        simpan_profil(daftar_pengguna)


# NOTES 
def tampilkan_notes_user(username, daftar_pengguna):
    profil = daftar_pengguna[username].get('profile')
    if not profil:
        print("❌ Belum membuat profil. Buat profil di menu 'Profil Saya'.")
        jeda()
        return
    while True:
        bersihkan_layar()
        print(f"📑 CATATAN {profil.get('nama','User')}")
        notes = profil.get('notes',[])
        if not notes:
            print("❌ Belum ada catatan :(")
        else:
            for idx, n in enumerate(notes, 1):
                print(f"{idx}. {n}")
        print("\n1. Tambah catatan 📝")
        print("2. Hapus catatan 🗑️")
        print("0. Kembali")
        pil = input("Pilih: ").strip()
        if pil == "1":
            note = input("📃 Catatan baru: ")
            if note:
                notes.append(note)
        elif pil == "2":
            num = input("🗑️ Nomor catatan yang dihapus: ").strip()
            if num.isdigit() and 1<=int(num)<=len(notes):
                notes.pop(int(num)-1)
        elif pil == "0":
            daftar_pengguna[username]['profile']['notes'] = notes
            simpan_profil(daftar_pengguna)
            return
        else:
            print("❌ Pilihan tidak valid")
        daftar_pengguna[username]['profile']['notes'] = notes
        simpan_profil(daftar_pengguna)

def tampilkan_profil_rapi(profil):
    bersihkan_layar()
    print(f"=== PROFIL {profil.get('nama','User')} ===")
    print(f"👤 Nama          : {profil.get('nama','-')}")
    print(f"🏫 Kelas         : {profil.get('kelas','-')}")
    print(f"🎂 Umur          : {profil.get('umur','-')}")
    print(f"⏰ Waktu belajar  : {profil.get('waktu_belajar_preferensi','-')}")
    print(f"🎯 Cita-cita     : {profil.get('cita_cita','-')}")
    print(f"📚 Gaya belajar  : {profil.get('gaya_belajar','-')}")
    print(f"🚫 Tidak cocok  : {profil.get('bukan_gaya_belajar','-')}")
    print("\n⏱️ Aktivitas Harian (jam/hari)")
    print(f" - Tidur         : {profil.get('jam_tidur',0)}")
    print(f" - Belajar       : {profil.get('jam_belajar',0)}")
    print(f" - Bermain       : {profil.get('jam_bermain',0)}")
    print(f" - Sekolah       : {profil.get('jam_sekolah',0)}")
    print("\n📔 Mata Pelajaran:")
    mapel = profil.get('mata_pelajaran', {})
    if not mapel:
        print("  (Belum ada mata pelajaran)")
    else:
        for m, d in mapel.items():
            print(f"  - {m}: nilai {d.get('nilai','-')}, prioritas {d.get('prioritas','-')}")
            print(f"🏆 Total XP      : {profil.get('xp', 0)}")
            print(f"⭐ Level         : {profil.get('level', 1)}")
    todo = profil.get('todo',[])
    if not todo:
        print("  (Belum ada to-do list)")
    else:
        for i,t in enumerate(todo,1):
            status = "✓" if t.get('done') else "✗"
            print(f"  {i}) [{status}] {t.get('task','-')}")
    print("\n📌 Notes:")
    notes = profil.get('notes',[])
    if not notes:
        print("  (Belum ada catatan)")
    else:
        for i,n in enumerate(notes,1):
            print(f"  {i}. {n}")
    jeda()

# EDIT MAPEL 
def edit_mapel_user(username, daftar_pengguna):
    profil = daftar_pengguna[username].get('profile')
    if not profil:
        print("❌ Belum membuat profil. Buat profil di menu 'Profil Saya'.")
        jeda()
        return
    while True:
        bersihkan_layar()
        mapel = profil.get('mata_pelajaran', {})
        print(f" 🧺 EDIT / HAPUS MATA PELAJARAN — {profil.get('nama','User')} ===")
        if not mapel:
            print("❌ Belum ada mata pelajaran")
        else:
            for i, (m, d) in enumerate(mapel.items(), 1):
                print(f"{i}) {m}: nilai {d.get('nilai','-')}, prioritas {d.get('prioritas','-')}")
        print("\nMenu:")
        print("1️⃣ Tambah mapel")
        print("2️⃣ Ubah nilai mapel")
        print("3️⃣ Hapus mapel")
        print("0️⃣ Kembali")
        pilih = input("Pilih: ")
        if pilih == "1":
            nama_mapel = input("Nama mapel baru: ")
            if not nama_mapel:
                continue
            nilai = to_float(input(f"Nilai {nama_mapel}: "))
            while True:
                prioritas = input(f"Prioritas {nama_mapel} (tinggi/sedang/rendah): ")
                if prioritas in ['tinggi','sedang','rendah']:
                    break
                print("❌ Masukkan salah. Pilih: tinggi/sedang/rendah")
            mapel[nama_mapel] = {'nilai': nilai, 'prioritas': prioritas}
        elif pilih == "2":
            if not mapel:
                continue
            idx = input("Nomor mapel yang ingin diubah: ").strip()
            if not idx.isdigit() or int(idx) < 1 or int(idx) > len(mapel):
                continue
            nama_mapel = list(mapel.keys())[int(idx)-1]
            nilai_input = input(f"Nilai baru {nama_mapel} (enter untuk tetap {mapel[nama_mapel]['nilai']}): ")
            nilai = to_float(nilai_input) if nilai_input != '' else mapel[nama_mapel]['nilai']
            while True:
                prioritas = input(f"Prioritas baru {nama_mapel} (tinggi/sedang/rendah, enter untuk tetap {mapel[nama_mapel]['prioritas']}): ")
                if not prioritas:
                    prioritas = mapel[nama_mapel]['prioritas']
                if prioritas in ['tinggi','sedang','rendah']:
                    break
                print("❌ Masukkan salah. Pilih: tinggi/sedang/rendah")
            mapel[nama_mapel] = {'nilai': nilai, 'prioritas': prioritas}
        elif pilih == "3":
            if not mapel:
                continue
            idx = input("Nomor mapel yang ingin dihapus: ").strip()
            if not idx.isdigit() or int(idx) < 1 or int(idx) > len(mapel):
                continue
            nama_mapel = list(mapel.keys())[int(idx)-1]
            konfirmasi = input(f"🙃 Yakin hapus {nama_mapel}? (y/n): ")
            if konfirmasi == 'y':
                mapel.pop(nama_mapel)
        elif pilih == "0":
            daftar_pengguna[username]['profile']['mata_pelajaran'] = mapel
            simpan_profil(daftar_pengguna)
            break
        daftar_pengguna[username]['profile']['mata_pelajaran'] = mapel
        simpan_profil(daftar_pengguna)
        
        

# HAPUS AKUN
def hapus_akun(daftar_pengguna, username):
    """
    😞 Hapus akun saat ini setelah kamu konfirmasi.
    """
    bersihkan_layar()
    print("=== HAPUS AKUN ===\n")
    konfirmasi = input(f"Yakin hapus akun '{username}' dan semua data profilnya? (y/n): ")
    if konfirmasi != 'y':
        print("❌ Penghapusan dibatalkan.")
        jeda()
        return False

    # PENGHAPUSAN
    if username in daftar_pengguna:
        del daftar_pengguna[username]
        simpan_profil(daftar_pengguna)
        print("🗑️ Akun berhasil dihapus.")
        jeda()
        return True
    else:
        print("❌ Akun tidak ditemukan.")
        jeda()
        return False


# MENU SETELAH LOGIN
def menu_setelah_login(username, daftar_pengguna):
    bersihkan_layar()
    data = daftar_pengguna.get(username, {})
    profil = data.get("profile", {})        
    jadwal = data.get("jadwal", {})         
    init_xp(profil)
    while True:
        bersihkan_layar()
        print(f"FOCUS StudyPlanner — {username}")
        print("1️⃣ Profil Saya")
        print("2️⃣ Panduan Gaya Belajar")
        print("3️⃣ Lihat Ringkasan Data Dan Jadwal Belajar Saya")
        print("4️⃣ Edit Mata Pelajaran")
        print("5️⃣ To-Do List")
        print("6️⃣ Reminder")
        print("7️⃣ Catatan")
        print("8️⃣ XP & Level")
        print("9️⃣ Hapus Akun")
        print("🔟Ganti Akun")
        print("0️⃣ Logout dari aplikasi")
        pilih = input("Pilih nomor: ")

        if pilih == "1":
            profil = daftar_pengguna[username].get('profile')
            if not profil:
                print("😔 Belum ada profil. Mari buat profil sekarang.")
                profil_baru = kumpulkan_data_pengguna()
                daftar_pengguna[username]['profile'] = profil_baru
                simpan_profil(daftar_pengguna)
                print("💾 Profil tersimpan.")
                jeda()
                continue
            tampilkan_profil_rapi(profil)
        

            while True:
                bersihkan_layar()
                print(f"=== PROFIL {profil.get('nama','User')} ===")
                print("1️⃣ Lihat profil")
                print("2️⃣ Edit profil")
                print("0️⃣ Kembali")
                sub = input("Pilih: ")
                
                if sub == "1":
                    bersihkan_layar()
                    print(json.dumps(profil, indent=4, ensure_ascii=False))
                    jeda()
                elif sub == "2":
                    print("💡 Kosongkan jika tidak ingin mengubah nilai")
                    nama = input(f"Nama [{profil.get('nama','')}]: ") or profil.get('nama')
                    kelas = input(f"Kelas [{profil.get('kelas','')}]: ") or profil.get('kelas')
                    umur = input(f"Umur [{profil.get('umur','')}]: ") or profil.get('umur')
                    waktu_pref = input(f"Waktu belajar terbaik [{profil.get('waktu_belajar_preferensi','')}]: ") or profil.get('waktu_belajar_preferensi')
                    while waktu_pref not in ['pagi','siang','malam','sore','dini hari']:
                        print("❌ Masukkan salah. Pilih: pagi/siang/malam/sore/dini hari")
                        waktu_pref = input("Waktu belajar terbaik: ") or profil.get('waktu_belajar_preferensi')
                    cita_cita = input(f"Cita-cita [{profil.get('cita_cita','')}]: ") or profil.get('cita_cita')

                    profil['nama'] = nama
                    profil['kelas'] = kelas
                    profil['umur'] = umur
                    profil['waktu_belajar_preferensi'] = waktu_pref
                    profil['cita_cita'] = cita_cita

                    daftar_pengguna[username]['profile'] = profil
                    simpan_profil(daftar_pengguna)
                    print("✅ Profil diperbarui!")
                    jeda()
                elif sub == "0":
                    break
                else:
                    print("❌ Pilihan tidak valid")
                    jeda()

        elif pilih == "2":
            profil = daftar_pengguna[username].get('profile')
            if not profil:
                print("😔 Belum membuat profil. Buat profil di opsi 'Profil Saya'.")
                jeda()
                continue
            gaya = profil.get('gaya_belajar','-')
            bukan = profil.get('bukan_gaya_belajar','-')

            bersihkan_layar()

            print(f"=== PANDUAN GAYA BELAJAR UNTUK {profil['nama']} ===")
            print(f"Gaya belajar utama yang cocok: {gaya}")
            print(f"Gaya belajar yang kurang cocok: {bukan}\n")

            panduan = {
                "Visual": [
                    "• Gunakan mindmap, diagram, tabel, dan warna stabilo.",
                    "• Tonton video ringkasan materi.",
                    "• Gunakan catatan rapi dan terstruktur.",
                    "• Tempel sticker note yang berisi rumus atau konsep."
                ],
                "Auditori": [
                    "• Rekam penjelasan dan dengarkan ulang.",
                    "• Belajar sambil membaca keras-keras.",
                    "• Ikut diskusi atau jelaskan materi ke teman.",
                    "• Gunakan musik instrumental ringan saat belajar."
                ],
                "Kinestetik": [
                    "• Gunakan kartu belajar (flashcard).",
                    "• Belajar sambil bergerak (jalan pelan atau berdiri).",
                    "• Praktik langsung, eksperimen, atau latihan soal.",
                    "• Gunakan timer metode Pomodoro."
                ],
            }

            gaya = gaya.capitalize()
            bukan = bukan.capitalize()

            if gaya in panduan:
                print(f"Panduan untuk gaya belajar {gaya}:")
                for p in panduan[gaya]:
                    print(p)
            else:
                print("❌ Belum ada panduan khusus untuk gaya ini.")

            print("\n⚠ Hindari metode berikut (kurang cocok untukmu):")
            if bukan in panduan:
                for p in panduan[bukan][:2]:
                    print(f"- {p}")
            else:
                print(f"- Tidak ada data khusus untuk gaya '{bukan}'")
            jeda()

        elif pilih == "3":
            profil = daftar_pengguna[username].get('profile')
            if not profil:
                print("😔 Belum ada profil. Mari buat profil sekarang.")
                profil = kumpulkan_data_pengguna()
                daftar_pengguna[username]['profile'] = profil
                simpan_profil(daftar_pengguna)

            mata = profil.get('mata_pelajaran')
            if not mata:
                print("🥲 Belum ada mata pelajaran. Tambahkan dulu di menu Edit Mapel.")
                jeda()
                continue

            total_prioritas = sum({'rendah':1,'sedang':2,'tinggi':3}.get(d.get('prioritas','sedang'),2) for d in mata.values())
            if total_prioritas == 0:
                total_prioritas = 1

            waktu_per_mata_pelajaran = {}
            harian = hitung_waktu_belajar_harian(profil)
            for nama, d in mata.items():
                weight = {'rendah':1,'sedang':2,'tinggi':3}.get(d.get('prioritas','sedang'),2)
                waktu_per_mata_pelajaran[nama] = round(weight / total_prioritas * harian * 7, 1) 

            jadwal = buat_jadwal_mingguan_fleksibel_input(waktu_per_mata_pelajaran)

            metrik = hitung_metrik(profil, waktu_per_mata_pelajaran)
            profil['xp'] = hitung_xp_harian(jadwal)
            profil['level'] = tentukan_level(profil['xp'])
            daftar_pengguna[username]['profile'] = profil
            simpan_profil(daftar_pengguna)

            tampilkan_ringkasan_profil(profil, waktu_per_mata_pelajaran, metrik, jadwal)
            ekspor_jadwal_belajar(profil, waktu_per_mata_pelajaran, jadwal, metrik)
            jeda()

        elif pilih == "4":
            edit_mapel_user(username, daftar_pengguna)

        elif pilih == "5":
            tampilkan_todolist_user(username, daftar_pengguna)

        elif pilih == "6":
            tampilkan_reminder_user(username, daftar_pengguna)

        elif pilih == "7":
            tampilkan_notes_user(username, daftar_pengguna)

        elif pilih == "8":
            profil = daftar_pengguna[username].get('profile')
            if not profil:
                print("❌ Belum membuat profil.")
                jeda()
                continue
            print(f"\nProfil: {profil.get('nama','-')}")
            print(f"Total XP: {profil['xp']}")
            print(f"Level   : {profil['level']}")
            jeda()

        elif pilih == "9":
            if hapus_akun(daftar_pengguna, username):
                return None
            
        elif pilih == "10":
            user_baru = ganti_akun(daftar_pengguna)
            if user_baru:
                return 'ganti'

        elif pilih == "0":
            print("Logout...")
            jeda()
            return None

        else:
            print("❌ Pilihan tidak valid")
            jeda()


if __name__=="__main__":
    main()