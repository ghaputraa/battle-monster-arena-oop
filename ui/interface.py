"""
Modul: ui/interface.py
Penanggung Jawab: Itsna Najmiatun Nafisah (2021912025015) & Selviana Putri (2021912025032)
Konsep OOP: Abstraction & Modular UI (Antarmuka Terminal/CLI interaktif)
"""


class GameUI:
    """Mengatur seluruh tampilan antarmuka pengguna berbasis Terminal/CLI."""

    def __init__(self, judul_game: str = "BATTLE MONSTER ARENA", lebar_layar: int = 62):
        self.judul_game = judul_game
        self.lebar_layar = lebar_layar

    def garis(self, karakter: str = "=") -> None:
        print(karakter * self.lebar_layar)

    def buat_bar(self, nilai: int, maksimum: int, panjang: int = 20) -> str:
        """Membuat visualisasi progress bar ASCII untuk HP dan Mana."""
        rasio = max(0.0, min(1.0, nilai / maksimum)) if maksimum > 0 else 0
        terisi = int(round(rasio * panjang))
        kosong = panjang - terisi
        return f"[{'#' * terisi}{'-' * kosong}] {nilai}/{maksimum}"

    def tampilkan_menu(self) -> str:
        """Menampilkan layar menu utama dan mengembalikan pilihan pengguna."""
        print()
        self.garis("=")
        print(f"{self.judul_game:^{self.lebar_layar}}")
        print(f"{'Proyek OOP Python — Kelompok B ITB VINUS Bogor':^{self.lebar_layar}}")
        self.garis("=")
        print("  [1] Mulai Petualangan Baru")
        print("  [2] Lihat Papan Skor Tertinggi (Highscore)")
        print("  [3] Panduan & Konsep OOP Game")
        print("  [4] Keluar")
        self.garis("-")
        return input("Pilih menu (1-4): ").strip()

    def tampilkan_status(self, player, monster, score_mgr, ronde: int) -> None:
        """Menampilkan status bar HP, Mana, Potion, Stage, dan Skor saat bertarung."""
        print()
        self.garis("=")
        header = f"STAGE {score_mgr.level} | RONDE {ronde} | SKOR: {score_mgr.get_skor()}"
        print(f"{header:^{self.lebar_layar}}")
        self.garis("-")
        print(f"HERO    : {player.nama}")
        print(f"  HP    : {self.buat_bar(player.get_hp(), player.get_max_hp())}")
        print(f"  Mana  : {self.buat_bar(player.mana, player.max_mana)} | Potion: {player.potion_count}x")
        print()
        print(f"MUSUH   : {monster.nama} [{monster.tipe_monster}]")
        print(f"  HP    : {self.buat_bar(monster.get_hp(), monster.get_max_hp())}")
        self.garis("-")

    def tampilkan_aksi_pemain(self) -> str:
        """Menampilkan pilihan aksi pada giliran pemain."""
        print("Pilih Aksi Giliranmu:")
        print("  [1] Serangan Pedang   (Damage Normal + Pulihkan 10 Mana)")
        print("  [2] Slash Nova        (Damage 1.8x — Butuh 30 Mana)")
        print("  [3] Minum Potion      (Pulihkan +40 HP)")
        return input("Masukkan pilihan (1-3): ").strip()

    def tampilkan_pesan(self, teks: str) -> None:
        print(f"  >> {teks}")

    def tampilkan_highscore(self, daftar_skor: list) -> None:
        """Menampilkan daftar 5 skor tertinggi dari file JSON."""
        print()
        self.garis("=")
        print(f"{'TOP 5 HIGHSCORE — BATTLE MONSTER ARENA':^{self.lebar_layar}}")
        self.garis("=")
        if not daftar_skor:
            print("  Belum ada catatan skor. Jadilah petarung pertama!")
        else:
            print(f"{'No':<4} {'Nama Hero':<18} {'Skor':<8} {'Stage':<7} {'Status':<12}")
            self.garis("-")
            for idx, item in enumerate(daftar_skor, start=1):
                print(
                    f"{idx:<4} {item['nama'][:17]:<18} {item['skor']:<8} "
                    f"Stg-{item['stage']:<3} {item['status']:<12}"
                )
        self.garis("=")
        input("Tekan ENTER untuk kembali ke menu utama...")

    def tampilkan_panduan(self) -> None:
        """Menampilkan aturan singkat permainan dan pemetaan pilar OOP."""
        print()
        self.garis("=")
        print(f"{'PANDUAN PERMAINAN & ARSITEKTUR OOP':^{self.lebar_layar}}")
        self.garis("=")
        print("Aturan Permainan:")
        print("  1. Kalahkan 3 gelombang monster (Goblin, Orc, & Naga Api) untuk menang.")
        print("  2. Setiap kemenangan stage memberi skor bonus & memulihkan +25 HP.")
        print("  3. Jika HP Hero mencapai 0, permainan berakhir (Game Over).")
        print("\nPenerapan 6 Class OOP:")
        print("  - Character    : Parent class dengan private __hp & __max_hp.")
        print("  - Player       : Child class mewarisi Character + override serang().")
        print("  - Monster      : Child class mewarisi Character + critical hit acak.")
        print("  - ScoreManager : Mengelola private __skor & file highscore.json.")
        print("  - GameUI       : Mengatur seluruh tampilan antarmuka Terminal.")
        print("  - BattleGame   : Mengoordinasikan objek (Composition) & game loop.")
        self.garis("=")
        input("Tekan ENTER untuk kembali ke menu utama...")

    def tampilkan_game_over(self, menang: bool, player, score_mgr) -> None:
        """Menampilkan layar akhir permainan (Menang atau Game Over)."""
        print()
        self.garis("=")
        judul_akhir = "SELAMAT! KAMU MENAKLUKKAN ARENA!" if menang else "GAME OVER — HERO TELAH GUGUR"
        print(f"{judul_akhir:^{self.lebar_layar}}")
        self.garis("=")
        print(f"  Nama Petarung      : {player.nama}")
        print(f"  Monster Dikalahkan : {score_mgr.monster_dikalahkan} / 3")
        print(f"  Total Skor Akhir   : {score_mgr.get_skor()} Poin")
        self.garis("=")
