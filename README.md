# Battle Monster Arena — Proyek Kelompok OOP Python

**Mata Kuliah:** Object Oriented Programming (OOP)  
**Program Studi:** Sistem Informasi — ITB VINUS Bogor (Tahun 2026)  
**Kelompok:** Kelompok B  

---

## 1. Gambaran Umum & Aturan Permainan
**Battle Monster Arena** adalah aplikasi permainan *turn-based RPG* berbasis teks (*Terminal/CLI*) yang dibangun menggunakan bahasa pemrograman **Python** dengan menerapkan seluruh pilar **Object Oriented Programming (OOP)** secara modular.

### Alur & Aturan Permainan:
1. **Menu Utama:** Pemain dapat memilih memulai petualangan baru, melihat papan skor tertinggi (*Top 5 Highscore*), membaca panduan OOP, atau keluar dari aplikasi.
2. **Pertarungan 3 Gelombang (*Stage*):** Pemain harus menaklukkan 3 musuh bertingkat secara berurutan:
   - **Stage 1:** *Goblin Penjaga* (Normal — HP: 70, ATK: 14, Hadiah: 100 Poin)
   - **Stage 2:** *Orc Lapis Baja* (Elite — HP: 105, ATK: 19, Hadiah: 200 Poin)
   - **Stage 3:** *Ignis Naga Api* (BOSS — HP: 145, ATK: 24, Hadiah: 350 Poin)
3. **Aksi Giliran Pemain:**
   - **Serangan Pedang:** Menghasilkan *damage* dasar + variasi acak (`+0` s.d. `+6`) dan memulihkan `+10 Mana`.
   - **Slash Nova (Jurus Spesial):** Menghasilkan *damage* `1.8x` dengan mengonsumsi `30 Mana`.
   - **Minum Potion:** Memulihkan `+40 HP` (maksimal tidak melebihi `max_hp`).
4. **Kondisi Menang & Kalah (*Game Over*):**
   - Setiap kemenangan *stage* memberikan poin hadiah, memulihkan `+25 HP`, dan menambah `+1 Potion`.
   - Jika seluruh 3 gelombang monster berhasil dikalahkan, pemain dinyatakan **MENANG**. Jika HP pemain mencapai `0`, permainan berakhir (**GAME OVER**) dan skor otomatis disimpan ke `data/highscore.json`.

---

## 2. Arsitektur 6 Class & Penerapan Pilar OOP

| Nama Class | Modul File | Konsep OOP Utama | Atribut & Method Kunci |
| :--- | :--- | :--- | :--- |
| **`Character`** | `models/character.py` | *Parent Class*, *Constructor* (`__init__`), *Encapsulation* | **Atribut:** `nama` (public), `__hp` & `__max_hp` (private), `_attack_power` (protected)<br>**Method:** `get_hp()`, `terima_damage()`, `pulihkan_hp()`, `is_alive()`, `serang()` |
| **`Player`** | `models/player.py` | *Inheritance*, *Polymorphism* (*Method Overriding*) | Mewarisi `Character` + `mana`, `max_mana`, `potion_count`<br>**Method:** `serang()` *(override)*, `jurus_spesial()`, `gunakan_potion()` |
| **`Monster`** | `models/monster.py` | *Inheritance*, *Polymorphism* (*Method Overriding*) | Mewarisi `Character` + `tipe_monster`, `poin_hadiah`<br>**Method:** `serang()` *(override dengan peluang 25% Critical Hit 1.75x)* |
| **`ScoreManager`** | `core/score_manager.py` | *Encapsulation*, *File Handling JSON* | **Atribut:** `__skor` (private), `level`, `monster_dikalahkan`, `file_path`<br>**Method:** `tambah_skor()`, `get_skor()`, `naik_level()`, `simpan_highscore()` |
| **`GameUI`** | `ui/interface.py` | *Abstraction*, *Modular CLI Interface* | **Atribut:** `judul_game`, `lebar_layar`<br>**Method:** `tampilkan_menu()`, `tampilkan_status()`, `tampilkan_highscore()`, `tampilkan_game_over()` |
| **`BattleGame`** | `core/game_engine.py` | *Composition / Aggregation*, *Game Loop* | Menggabungkan objek `Player`, `Monster`, `ScoreManager`, dan `GameUI`<br>**Method:** `jalankan_aplikasi()`, `mulai_permainan()`, `giliran_pemain()`, `giliran_monster()` |

---

## 3. Struktur Folder Proyek
```text
battle-monster-arena-oop/
├── main.py                  # Entry point utama aplikasi
├── README.md                # Dokumentasi proyek
├── models/
│   ├── __init__.py
│   ├── character.py         # Parent Class Character
│   ├── player.py            # Child Class Player
│   └── monster.py           # Child Class Monster
├── core/
│   ├── __init__.py
│   ├── game_engine.py       # Class BattleGame (Game Engine)
│   └── score_manager.py     # Class ScoreManager (Manajemen Skor & JSON)
├── ui/
│   ├── __init__.py
│   └── interface.py         # Class GameUI (Tampilan Terminal/CLI)
└── data/
    └── highscore.json       # Penyimpanan riwayat 5 skor tertinggi
```

---

## 4. Susunan Tim & Pembagian Tugas (Kelompok B)

| No | Nama Lengkap | NIM | Divisi & Peran | Tanggung Jawab Utama |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **Angga Putra Prasetia Nugraha** | `2021912025003` | **Divisi 1:** Ketua / Project Manager *(merangkap Anggota 12)* | Koordinasi jadwal, integrasi folder proyek (`main.py`), memimpin presentasi, produksi video demo (3–5 menit), & slide presentasi. |
| 2 | **Novita Sulistiawati** | `2021912025025` | **Divisi 1:** Analis Sistem & Game Designer | Merancang aturan permainan (*game rules*), tingkat kesulitan, kondisi menang/kalah, serta menyusun Bab I & Bab III. |
| 3 | **Kayla Yasa** | `2021912025037` | **Divisi 1:** Perancang UML & Arsitek OOP | Merancang Class Diagram (UML) lengkap dengan tanda akses (`+`, `-`, `#`) & relasi antar-class, serta menyusun Bab II. |
| 4 | **Bintang Amelia Putri** | `2021912025005` | **Divisi 2:** Programmer Modul Pemain | Mengembangkan parent class `Character` (`models/character.py`) dan child class `Player` (`models/player.py`). |
| 5 | **Muhamad Sendi Padillah** | `2021912025018` | **Divisi 2:** Programmer Modul Musuh | Mengembangkan child class `Monster` (`models/monster.py`) dengan variasi musuh/boss dan *polymorphism* serangan acak. |
| 6 | **Neisya Zaqia Nurjamil** | `2021912025023` | **Divisi 2:** Programmer Logika Permainan | Mengembangkan class `BattleGame` (`core/game_engine.py`) untuk *game loop*, pergantian stage, & deteksi pemenang. |
| 7 | **Aisyah Alidawati** | `2021912025001` | **Divisi 3:** Programmer Skor & Status | Mengembangkan class `ScoreManager` (`core/score_manager.py`) dan penyimpanan riwayat skor ke `data/highscore.json`. |
| 8 | **Itsna Najmiatun Nafisah** | `2021912025015` | **Divisi 3:** Programmer Antarmuka (UI) | Mengembangkan class `GameUI` (`ui/interface.py`) untuk menu utama, status bar HP/Mana/Skor, & layar akhir. |
| 9 | **Selviana Putri** | `2021912025032` | **Divisi 3:** Desain Aset & Dokumentasi Kode | Menyiapkan tampilan visual ASCII/ikon teks serta merapikan *docstring* dan komentar pada seluruh file `.py`. |
| 10 | **Hafizh Aditya Purnomo** | `2021912025013` | **Divisi 4:** Quality Assurance (QA) | Menyusun skenario uji (*Black-Box Testing*), pengujian fungsional, dokumentasi *screenshot*, & menulis Bab V. |
| 11 | **Oyang Syafrudin** | `2021912025026` | **Divisi 4:** Penyusun Laporan Akhir PDF | Menggabungkan Bab I–VI, lampiran source code, diagram UML, tabel pengujian, & *screenshot* menjadi laporan PDF final. |

---

## 5. Cara Menjalankan Aplikasi
1. Pastikan **Python 3.8+** sudah terpasang pada perangkat Anda.
2. Clone atau buka folder proyek ini di terminal/VS Code:
   ```bash
   git clone https://github.com/ghaputraa/battle-monster-arena-oop.git
   cd battle-monster-arena-oop
   ```
3. Jalankan aplikasi melalui file utama:
   ```bash
   python main.py
   ```
   *(atau gunakan `python3 main.py` pada lingkungan Linux/macOS/GitHub Codespaces)*.