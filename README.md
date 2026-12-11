# Battle Monster Arena — Proyek Kelompok OOP Python (Dual-Mode CLI & Visual 2D Tkinter)

**Mata Kuliah:** Object Oriented Programming (OOP)  
**Program Studi:** Sistem Informasi — ITB VINUS Bogor (Tahun 2026)  
**Kelompok:** Kelompok B  

---

## 1. Gambaran Umum & Fitur Utama
**Battle Monster Arena** adalah permainan *turn-based RPG* yang dibangun menggunakan bahasa pemrograman **Python** dengan menerapkan seluruh pilar **Object Oriented Programming (OOP)** secara modular dan mendukung **Dual-Mode Interface**:

1. **Mode Terminal / CLI (`python main.py`):** Antarmuka berbasis teks ringan untuk eksekusi cepat di terminal maupun GitHub Codespaces.
2. **Mode Visual 2D Tkinter GUI (`python main.py --gui`):** Antarmuka grafis 2D berbasis `tkinter.Canvas` (standar bawaan Python tanpa `pip install`) yang dilengkapi:
   - Latar arena malam, bulan purnama, pegunungan, dan lantai batu.
   - Ilustrasi vektor 2D *Hero Ksatria* serta 3 monster bertingkat (*Goblin Penjaga*, *Orc Lapis Baja*, dan *Boss Ignis Naga Api*).
   - Animasi serangan tebasan pedang, bola energi ungu *Slash Nova*, kilatan ledakan, efek getar karakter, dan angka *damage/heal* melayang.
   - Papan *Top 5 Highscore* tersimpan otomatis dalam `data/highscore.json`.

---

## 2. Arsitektur Class & Penerapan Pilar OOP

| Nama Class | Modul File | Konsep OOP Utama | Atribut & Method Kunci |
| :--- | :--- | :--- | :--- |
| **`Character`** | `models/character.py` | *Parent Class*, *Constructor*, *Encapsulation* | **Atribut:** `nama` (public), `__hp` & `__max_hp` (private), `_attack_power` (protected)<br>**Method:** `get_hp()`, `terima_damage()`, `pulihkan_hp()`, `is_alive()`, `serang()` |
| **`Player`** | `models/player.py` | *Inheritance*, *Polymorphism* (*Method Overriding*) | Mewarisi `Character` + `mana`, `max_mana`, `potion_count`<br>**Method:** `serang()` *(override)*, `jurus_spesial()`, `gunakan_potion()` |
| **`Monster`** | `models/monster.py` | *Inheritance*, *Polymorphism* (*Method Overriding*) | Mewarisi `Character` + `tipe_monster`, `poin_hadiah`<br>**Method:** `serang()` *(override dengan peluang 25% Critical Hit 1.75x)* |
| **`ScoreManager`** | `core/score_manager.py` | *Encapsulation*, *File Handling JSON* | **Atribut:** `__skor` (private), `level`, `monster_dikalahkan`, `file_path`<br>**Method:** `tambah_skor()`, `get_skor()`, `naik_level()`, `simpan_highscore()` |
| **`GameUI`** | `ui/interface.py` | *Abstraction*, *Modular CLI Interface* | **Method:** `tampilkan_menu()`, `tampilkan_status()`, `tampilkan_highscore()`, `tampilkan_game_over()` |
| **`TkinterGameUI`** | `ui/gui_tkinter.py` | *Abstraction*, *Visual 2D Canvas GUI* | **Method:** `tampilkan_menu_gui()`, `bangun_layar_arena()`, `gambar_scene()`, `eksekusi_giliran()` |
| **`BattleGame`** | `core/game_engine.py` | *Composition / Aggregation*, *Dual-Mode Engine* | Menggabungkan objek `Player`, `Monster`, `ScoreManager`, dan `GameUI`/`TkinterGameUI`<br>**Method:** `inisialisasi_sesi()`, `jalankan_aplikasi()`, `mulai_permainan()` |

---

## 3. Struktur Folder Proyek
```text
battle-monster-arena-oop/
├── main.py                  # Entry point utama (--gui untuk Visual 2D Tkinter, default CLI)
├── README.md                # Dokumentasi proyek, arsitektur class & anggota tim
├── .gitignore               # Pengabaian cache Python (__pycache__)
├── models/
│   ├── __init__.py
│   ├── character.py         # Parent Class Character
│   ├── player.py            # Child Class Player
│   └── monster.py           # Child Class Monster
├── core/
│   ├── __init__.py
│   ├── game_engine.py       # Class BattleGame (Game Engine Dual-Mode)
│   └── score_manager.py     # Class ScoreManager (Manajemen Skor & JSON)
├── ui/
│   ├── __init__.py
│   ├── interface.py         # Class GameUI (Tampilan Terminal/CLI)
│   └── gui_tkinter.py       # Class TkinterGameUI (Tampilan Visual 2D Canvas)
├── data/
│   └── highscore.json       # Penyimpanan riwayat 5 skor tertinggi
└── assets/
    └── README.md            # Keterangan aset grafis vektor prosedural (Tkinter Canvas)
```

---

## 4. Susunan Tim & Pembagian Tugas (Kelompok B)

| No | Nama Lengkap | NIM | Divisi & Peran | Tanggung Jawab Utama |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **Angga Putra Prasetia Nugraha** | `2021912025003` | **Divisi 1:** Ketua / Project Manager *(merangkap Anggota 12)* | Koordinasi jadwal, integrasi repositori (`main.py`), audit kode, memimpin presentasi, produksi video demo (3–5 menit), & slide presentasi. |
| 2 | **Novita Sulistiawati** | `2021912025025` | **Divisi 1:** Analis Sistem & Game Designer | Merancang aturan permainan (*game rules*), kurva kesulitan 3 stage, kondisi menang/kalah, serta menyusun Bab I & Bab III. |
| 3 | **Kayla Yasa** | `2021912025037` | **Divisi 1:** Perancang UML & Arsitek OOP | Merancang Class Diagram (UML) lengkap dengan tanda akses (`+`, `-`, `#`) & relasi antar-class, serta menyusun Bab II. |
| 4 | **Bintang Amelia Putri** | `2021912025005` | **Divisi 2:** Programmer Modul Pemain | Mengembangkan parent class `Character` (`models/character.py`) dan child class `Player` (`models/player.py`). |
| 5 | **Muhamad Sendi Padillah** | `2021912025018` | **Divisi 2:** Programmer Modul Musuh | Mengembangkan child class `Monster` (`models/monster.py`) dengan variasi 3 gelombang musuh & serangan *critical*. |
| 6 | **Neisya Zaqia Nurjamil** | `2021912025023` | **Divisi 2:** Programmer Logika Permainan | Mengembangkan class `BattleGame` (`core/game_engine.py`) untuk *game loop*, pergantian stage, & dukungan *Dual-Mode*. |
| 7 | **Aisyah Alidawati** | `2021912025001` | **Divisi 3:** Programmer Skor & Status | Mengembangkan class `ScoreManager` (`core/score_manager.py`) dan penyimpanan riwayat skor ke `data/highscore.json`. |
| 8 | **Itsna Najmiatun Nafisah** | `2021912025015` | **Divisi 3:** Programmer Antarmuka (UI) | Mengembangkan antarmuka `GameUI` (`ui/interface.py`) dan `TkinterGameUI` (`ui/gui_tkinter.py`). |
| 9 | **Selviana Putri** | `2021912025032` | **Divisi 3:** Desain Aset & Dokumentasi Kode | Merancang ilustrasi vektor 2D arena & karakter pada `TkinterGameUI`, keterangan `assets/`, serta merapikan *docstring*. |
| 10 | **Hafizh Aditya Purnomo** | `2021912025013` | **Divisi 4:** Quality Assurance (QA) | Menyusun skenario uji (*Black-Box Testing* CLI & GUI), dokumentasi *screenshot*, & menulis Bab V. |
| 11 | **Oyang Syafrudin** | `2021912025026` | **Divisi 4:** Penyusun Laporan Akhir PDF | Menggabungkan Bab I–VI, lampiran source code, diagram UML, tabel pengujian, & *screenshot* menjadi laporan PDF final. |

---

## 5. Cara Menjalankan Aplikasi
1. Pastikan **Python 3.8+** sudah terpasang pada perangkat Anda.
2. Clone repositori dan masuk ke direktori proyek:
   ```bash
   git clone https://github.com/ghaputraa/battle-monster-arena-oop.git
   cd battle-monster-arena-oop
   ```
3. Jalankan sesuai mode yang diinginkan:
   - **Mode Terminal / CLI:**
     ```bash
     python main.py
     ```
   - **Mode Visual 2D Tkinter GUI:**
     ```bash
     python main.py --gui
     ```
