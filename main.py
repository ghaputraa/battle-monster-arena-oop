"""
Titik Masuk Utama (Entry Point) Aplikasi Battle Monster Arena
Penanggung Jawab Integrasi: Angga Putra Prasetia Nugraha (2021912025003)
Program Studi Sistem Informasi — ITB VINUS Bogor (2026)

Cara menjalankan:
  - Mode Terminal/CLI : python main.py
  - Mode Visual 2D GUI: python main.py --gui
"""

import sys
from core.game_engine import BattleGame


def main():
    mode_gui = "--gui" in sys.argv
    game = BattleGame(mode_gui=mode_gui)
    game.jalankan_aplikasi()


if __name__ == "__main__":
    main()
