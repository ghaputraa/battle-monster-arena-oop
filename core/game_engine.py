"""
Modul: core/game_engine.py
Penanggung Jawab: Neisya Zaqia Nurjamil (2021912025023)
Konsep OOP: Composition / Aggregation (menggabungkan objek Player, Monster, ScoreManager, dan GameUI/TkinterGameUI)
"""

from models.player import Player
from models.monster import Monster
from core.score_manager import ScoreManager
from ui.interface import GameUI
from ui.gui_tkinter import TkinterGameUI


class BattleGame:
    """Kelas utama pengendali alur pertarungan (Game Engine) Battle Monster Arena."""

    def __init__(self, mode_gui: bool = False):
        self.mode_gui = mode_gui
        self.score_mgr = ScoreManager()
        self.player = None
        self.daftar_monster = []
        self.ui = TkinterGameUI(self) if mode_gui else GameUI()

    def _siapkan_gelombang_monster(self) -> list:
        return [
            Monster("Goblin Penjaga", hp=70, attack_power=14, tipe_monster="Stage 1 - Normal", poin_hadiah=100),
            Monster("Orc Lapis Baja", hp=105, attack_power=19, tipe_monster="Stage 2 - Elite", poin_hadiah=200),
            Monster("Ignis Naga Api", hp=145, attack_power=24, tipe_monster="Stage 3 - BOSS", poin_hadiah=350),
        ]

    def inisialisasi_sesi(self, nama_hero: str) -> None:
        nama_bersih = nama_hero.strip() if nama_hero.strip() else "Ksatria Vinus"
        self.player = Player(nama=nama_bersih, hp=120, attack_power=22)
        self.score_mgr = ScoreManager()
        self.daftar_monster = self._siapkan_gelombang_monster()

    def jalankan_aplikasi(self) -> None:
        if self.mode_gui:
            self.ui.jalankan()
            return

        while True:
            pilihan = self.ui.tampilkan_menu()
            if pilihan == "1":
                self.mulai_permainan()
            elif pilihan == "2":
                self.ui.tampilkan_highscore(self.score_mgr.muat_highscore())
            elif pilihan == "3":
                self.ui.tampilkan_panduan()
            elif pilihan == "4":
                print("\nTerima kasih telah memainkan Battle Monster Arena! Sampai jumpa.")
                break
            else:
                self.ui.tampilkan_pesan("Pilihan tidak valid. Silakan masukkan angka 1 - 4.")

    def mulai_permainan(self) -> None:
        nama_hero = input("\nMasukkan nama Hero kamu (default: Ksatria Vinus): ").strip()
        self.inisialisasi_sesi(nama_hero)
        self.ui.tampilkan_pesan(f"Selamat datang di arena, {self.player.nama}! Bersiaplah bertarung!")

        semua_menang = True
        for indeks, monster in enumerate(self.daftar_monster):
            hasil_stage = self._bertarung_satu_stage(monster)
            if not hasil_stage:
                semua_menang = False
                break

            if indeks < len(self.daftar_monster) - 1:
                self.score_mgr.naik_level()
                pulih_stage = self.player.pulihkan_hp(25)
                self.player.potion_count += 1
                self.ui.tampilkan_pesan(
                    f"STAGE CLEAR! +{pulih_stage} HP dipulihkan & mendapat +1 Potion untuk stage berikutnya!"
                )
            else:
                self.score_mgr.monster_dikalahkan += 1

        status_akhir = "MENANG" if semua_menang else "GAME OVER"
        self.score_mgr.simpan_highscore(self.player.nama, status_akhir)
        self.ui.tampilkan_game_over(semua_menang, self.player, self.score_mgr)
        input("Tekan ENTER untuk kembali ke Menu Utama...")

    def _bertarung_satu_stage(self, monster: Monster) -> bool:
        ronde = 1
        while self.player.is_alive() and monster.is_alive():
            self.ui.tampilkan_status(self.player, monster, self.score_mgr, ronde)
            self.giliran_pemain(monster)

            if not monster.is_alive():
                self.score_mgr.tambah_skor(monster.poin_hadiah)
                self.ui.tampilkan_pesan(
                    f"{monster.nama} telah dikalahkan! Kamu memperoleh +{monster.poin_hadiah} Poin!"
                )
                return True

            self.giliran_monster(monster)
            ronde += 1

        return self.player.is_alive()

    def giliran_pemain(self, monster: Monster) -> None:
        while True:
            aksi = self.ui.tampilkan_aksi_pemain()
            if aksi == "1":
                hasil = self.player.serang(monster)
                self.ui.tampilkan_pesan(hasil["pesan"])
                break
            elif aksi == "2":
                hasil = self.player.jurus_spesial(monster)
                self.ui.tampilkan_pesan(hasil["pesan"])
                if hasil["berhasil"]:
                    break
            elif aksi == "3":
                hasil = self.player.gunakan_potion()
                self.ui.tampilkan_pesan(hasil["pesan"])
                if hasil["berhasil"]:
                    break
            else:
                self.ui.tampilkan_pesan("Input tidak dikenal. Pilih 1, 2, atau 3.")

    def giliran_monster(self, monster: Monster) -> None:
        hasil = monster.serang(self.player)
        self.ui.tampilkan_pesan(hasil["pesan"])
