"""
Titik Masuk Utama (Entry Point) Aplikasi Battle Monster Arena
Penanggung Jawab Integrasi: Angga Putra Prasetia Nugraha (2021912025003)
Program Studi Sistem Informasi — ITB VINUS Bogor (2026)
"""

from core.game_engine import BattleGame


def main():
    game = BattleGame()
    game.jalankan_aplikasi()


if __name__ == "__main__":
    main()
