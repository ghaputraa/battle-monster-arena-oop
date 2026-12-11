# Battle Monster Arena V2 — Proyek Kelompok OOP Python (Multi-Class RPG & Visual 2D Tkinter)

**Mata Kuliah:** Object Oriented Programming (OOP)  
**Program Studi:** Sistem Informasi — ITB VINUS Bogor (Tahun 2026)  
**Kelompok:** Kelompok B  

---

## 1. Gambaran Umum & Fitur Utama (Versi 2.0)
**Battle Monster Arena V2** adalah permainan *turn-based RPG* yang dibangun menggunakan bahasa pemrograman **Python** dengan menerapkan seluruh pilar **Object Oriented Programming (OOP)** secara modular serta mendukung **Dual-Mode Interface**:

1. **Mode Terminal / CLI (`python main.py`):** Antarmuka berbasis teks interaktif untuk eksekusi cepat di terminal maupun GitHub Codespaces, lengkap dengan pemilihan kelas karakter dan *Armory Shop*.
2. **Mode Visual 2D Tkinter GUI (`python main.py --gui`):** Antarmuka grafis 2D berbasis `tkinter.Canvas` (standar bawaan Python tanpa instalasi library pihak ketiga) yang dilengkapi:
   - **Multi-Class Hero (`Knight`, `Mage`, `Assassin`):** Tiga pilihan peran dengan tampilan karakter berbeda, statistik unik, serta jurus spesial dan efek status (*Stun*, *Burn*, dan *Dodge*).
   - **Taktik Pertarungan & Boss Phase 2 (*Rage Mode*):** Opsi **Guard & Fokus** (mengurangi 60% *damage* & memulihkan +20 Mana), efek *Burn* & *Stun*, serta perubahan fase *Boss Ignis Naga Api* menjadi *Rage Mode* saat HP $\le 50\%$.
   - **Armory Shop Antar-Stage:** Sistem peningkatan peralatan permanen (`+6 ATK`, `+25 Max HP`, `+20 Max Mana`) dan pembelian *Super Potion* (+80 HP) menggunakan *Gold* hasil kemenangan stage.
   - **Smooth Tween Animation, Particle FX & Retro Sound:** Gerakan serangan bertahap, efek ledakan partikel, angka *damage/heal* melayang, dan efek suara retro lintas-platform (`ui/sound_fx.py`).
   - **Papan Top 5 Highscore:** Menyimpan riwayat nama, kelas hero, skor, stage, dan status akhir secara persisten dalam `data/highscore.json`.

---

## 2. Arsitektur Class & Penerapan Pilar OOP

| Nama Class | Modul File | Konsep OOP Utama | Atribut & Method Kunci |
| :--- | :--- | :--- | :--- |
| **`Character`** | `models/character.py` | *Parent Class*, *Constructor*, *Encapsulation* | **Atribut:** `nama` (public), `__hp` & `__max_hp` (private), `_attack_power` (protected), `sedang_bertahan`, `burn_turns`, `stunned`<br>**Method:** `get_hp()`, `tingkatkan_max_hp()`, `tingkatkan_attack()`, `terima_damage()`, `pulihkan_hp()`, `terapkan_burn()`, `proses_status_awal_giliran()` |
| **`Player`** | `models/player.py` | *Inheritance*, *Polymorphism* (*Method Overriding*) | Mewarisi `Character` + `kelas_hero`, `mana`, `max_mana`, `potion_count`, `super_potion_count`, `gold`, `peluang_dodge`<br>**Method:** `serang()`, `jurus_spesial()`, `gunakan_potion()`, `bertahan_dan_fokus()` |
| **`Knight` / `Mage` / `Assassin`** | `models/player.py` | *Multi-Level Inheritance*, *Polymorphism* | Mewarisi `Player` dengan spesialisasi peran:<br>• `Knight`: *Shield Bash* (peluang 65% *Stun*)<br>• `Mage`: *Meteor Burn* (efek *Burn* 2 giliran)<br>• `Assassin`: pasif 28% *Dodge* & *Shadow Strike* |
| **`Monster`** | `models/monster.py` | *Inheritance*, *Polymorphism* (*Boss Rage Mode*) | Mewarisi `Character` + `tipe_monster`, `poin_hadiah`, `gold_hadiah`, `is_boss`, `rage_mode`<br>**Method:** `cek_dan_aktifkan_rage()`, `serang()` *(peluang Critical Hit & efek Burn pada Boss)* |
| **`ScoreManager`** | `core/score_manager.py` | *Encapsulation*, *File Handling JSON* | **Atribut:** `__skor` (private), `level`, `monster_dikalahkan`, `file_path`<br>**Method:** `tambah_skor()`, `get_skor()`, `naik_level()`, `simpan_highscore()`, `muat_highscore()` |
| **`ArmoryShop`** | `core/shop.py` | *Composition*, *Inventory & Upgrade System* | **Atribut:** `KATALOG` (daftar item peningkatan ATK, Max HP, Super Potion, & Max Mana)<br>**Method:** `beli_item()` |
| **`GameUI`** | `ui/interface.py` | *Abstraction*, *Modular CLI Interface* | **Method:** `tampilkan_menu()`, `tampilkan_pilih_kelas()`, `tampilkan_status()`, `tampilkan_toko()`, `tampilkan_highscore()`, `tampilkan_game_over()` |
| **`TkinterGameUI`** | `ui/gui_tkinter.py` | *Abstraction*, *Visual 2D Canvas GUI* | **Method:** `tampilkan_menu_gui()`, `bangun_layar_arena()`, `gambar_scene()`, `_animasi_maju()`, `eksekusi_giliran()`, `tampilkan_armory_shop_gui()` |
| **`SoundFX`** | `ui/sound_fx.py` | *Encapsulation*, *Cross-Platform Audio* | **Atribut:** `aktif`, `_winsound`<br>**Method:** `mainkan()`, `_play_seq()` *(efek suara asynchronous via threading)* |
| **`BattleGame`** | `core/game_engine.py` | *Composition / Aggregation*, *Dual-Mode Engine* | Menggabungkan objek `Player` (`Knight`/`Mage`/`Assassin`), `Monster`, `ScoreManager`, `ArmoryShop`, & `GameUI`/`TkinterGameUI`<br>**Method:** `inisialisasi_sesi()`, `jalankan_aplikasi()`, `mulai_permainan()` |

---

## 3. Struktur Folder Proyek
```text
battle-monster-arena-oop/
├── main.py                  # Entry point utama (--gui untuk Visual 2D Tkinter, default CLI)
├── README.md                # Dokumentasi proyek, arsitektur class V2 & anggota tim
├── .gitignore               # Pengabaian cache Python (__pycache__)
├── models/
│   ├── __init__.py
│   ├── character.py         # Parent Class Character (Encapsulation & Status Effects)
│   ├── player.py            # Child Class Player, Knight, Mage, & Assassin
│   └── monster.py           # Child Class Monster & Boss Rage Mode
├── core/
│   ├── __init__.py
│   ├── game_engine.py       # Class BattleGame (Game Engine Dual-Mode)
│   ├── score_manager.py     # Class ScoreManager (Manajemen Skor & JSON)
│   └── shop.py              # Class ArmoryShop (Sistem Upgrade Antar-Stage)
├── ui/
│   ├── __init__.py
│   ├── interface.py         # Class GameUI (Tampilan Terminal/CLI)
│   ├── gui_tkinter.py       # Class TkinterGameUI (Tampilan Visual 2D Canvas & Animasi)
│   └── sound_fx.py          # Class SoundFX (Efek Audio Retro Lintas-Platform)
├── data/
│   └── highscore.json       # Penyimpanan riwayat 5 skor tertinggi
└── assets/
    └── README.md            # Keterangan aset grafis vektor prosedural & audio
```

---

## 4. Susunan Tim & Pembagian Tugas (Kelompok B)

| No | Nama Lengkap | NIM | Divisi & Peran | Tanggung Jawab Utama |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **Angga Putra Prasetia Nugraha** | `2021912025003` | **Divisi 1:** Ketua / Project Manager *(merangkap Anggota 12)* | Koordinasi jadwal, integrasi repositori (`main.py`), audit kode, memimpin presentasi, produksi video demo (3–5 menit), & slide presentasi. |
| 2 | **Novita Sulistiawati** | `2021912025025` | **Divisi 1:** Analis Sistem & Game Designer | Merancang aturan permainan (*game rules*), keseimbangan 3 kelas hero, ekonomi *Armory Shop*, kurva 3 stage, serta menyusun Bab I & Bab III. |
| 3 | **Kayla Yasa** | `2021912025037` | **Divisi 1:** Perancang UML & Arsitek OOP | Merancang Class Diagram (UML) lengkap dengan *multi-level inheritance* (`Knight`, `Mage`, `Assassin`), tanda akses (`+`, `-`, `#`), & relasi antar-class, serta menyusun Bab II. |
| 4 | **Bintang Amelia Putri** | `2021912025005` | **Divisi 2:** Programmer Modul Pemain | Mengembangkan parent class `Character` (`models/character.py`) serta hierarki `Player`, `Knight`, `Mage`, dan `Assassin` (`models/player.py`). |
| 5 | **Muhamad Sendi Padillah** | `2021912025018` | **Divisi 2:** Programmer Modul Musuh | Mengembangkan child class `Monster` (`models/monster.py`) dengan variasi 3 gelombang musuh, serangan *critical*, dan mekanisme *Boss Rage Mode*. |
| 6 | **Neisya Zaqia Nurjamil** | `2021912025023` | **Divisi 2:** Programmer Logika Permainan | Mengembangkan class `BattleGame` (`core/game_engine.py`) dan `ArmoryShop` (`core/shop.py`) untuk alur pertarungan, efek status, & *Dual-Mode*. |
| 7 | **Aisyah Alidawati** | `2021912025001` | **Divisi 3:** Programmer Skor & Status | Mengembangkan class `ScoreManager` (`core/score_manager.py`) dan penyimpanan riwayat skor beserta kelas hero ke `data/highscore.json`. |
| 8 | **Itsna Najmiatun Nafisah** | `2021912025015` | **Divisi 3:** Programmer Antarmuka (UI) | Mengembangkan antarmuka `GameUI` (`ui/interface.py`), `TkinterGameUI` (`ui/gui_tkinter.py`), dan integrasi layar *Armory Shop*. |
| 9 | **Selviana Putri** | `2021912025032` | **Divisi 3:** Desain Aset, Animasi & Audio | Merancang ilustrasi vektor 2D untuk 3 kelas hero & 3 monster, animasi *tweening*, partikel efek, modul suara `SoundFX` (`ui/sound_fx.py`), & `assets/`. |
| 10 | **Hafizh Aditya Purnomo** | `2021912025013` | **Divisi 4:** Quality Assurance (QA) | Menyusun skenario uji (*Black-Box Testing* untuk 3 kelas hero, shop, boss rage, CLI & GUI), dokumentasi *screenshot*, & menulis Bab V. |
| 11 | **Oyang Syafrudin** | `2021912025026` | **Divisi 4:** Penyusun Laporan Akhir PDF | Menggabungkan Bab I–VI, lampiran source code V2, diagram UML, tabel pengujian, & *screenshot* menjadi laporan PDF final. |

---

## 5. Cara Menjalankan Aplikasi
1. Pastikan **Python 3.8+** sudah terpasang pada perangkat Anda.
2. Clone repositori dan masuk ke direktori proyek:
   ```bash
   git clone https://github.com/ghaputraa/battle-monster-arena-oop.git
   cd battle-monster-arena-oop
   ```
3. Jalankan sesuai mode yang diinginkan:
   - **Mode Visual 2D Tkinter GUI (Direkomendasikan):**
     ```bash
     python main.py --gui
     ```
   - **Mode Terminal / CLI:**
     ```bash
     python main.py
     ```