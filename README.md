# Battle Monster Arena — Proyek Kelompok OOP Python (Kelompok B)

Aplikasi game berbasis teks (*Terminal/CLI*) dengan penerapan lengkap pilar **Object Oriented Programming (OOP)** menggunakan bahasa pemrograman Python.

## Struktur Folder Proyek
```text
proyek_game_oop/
├── main.py                  # Entry point utama aplikasi
├── models/
│   ├── __init__.py
│   ├── character.py         # Parent Class Character (Encapsulation)
│   ├── player.py            # Child Class Player (Inheritance & Polymorphism)
│   └── monster.py           # Child Class Monster (Inheritance & Polymorphism)
├── core/
│   ├── __init__.py
│   ├── game_engine.py       # Class BattleGame (Composition & Game Loop)
│   └── score_manager.py     # Class ScoreManager (Encapsulation & JSON File Handling)
├── ui/
│   ├── __init__.py
│   └── interface.py         # Class GameUI (Modular CLI Interface)
└── data/
    └── highscore.json       # Penyimpanan riwayat 5 skor tertinggi
```

## Cara Menjalankan di VS Code / GitHub Codespaces / Terminal
1. Buka terminal di dalam folder `proyek_game_oop/`.
2. Jalankan perintah:
   ```bash
   python main.py
   ```
   *(atau `python3 main.py` pada lingkungan Linux/macOS/Codespaces)*
