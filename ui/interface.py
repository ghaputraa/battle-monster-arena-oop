"""
Modul: ui/interface.py
Penanggung Jawab: Itsna Najmiatun Nafisah (2021912025015) & Selviana Putri (2021912025032)
Konsep OOP: Abstraction & Modular Terminal/CLI Interface
"""


class GameUI:
    """Mengatur tampilan antarmuka pengguna berbasis Terminal/CLI."""

    def __init__(self, judul_game: str = "BATTLE MONSTER ARENA V2", lebar_layar: int = 66):
        self.judul_game = judul_game
        self.lebar_layar = lebar_layar

    def garis(self, karakter: str = "=") -> None:
        print(karakter * self.lebar_layar)

    def buat_bar(self, nilai: int, maksimum: int, panjang: int = 20) -> str:
        rasio = max(0.0, min(1.0, nilai / maksimum)) if maksimum > 0 else 0
        terisi = int(round(rasio * panjang))
        kosong = panjang - terisi
        return f"[{'#' * terisi}{'-' * kosong}] {nilai}/{maksimum}"

    def tampilkan_menu(self) -> str:
        print()
        self.garis("=")
        print(f"{self.judul_game:^{self.lebar_layar}}")
        print(f"{'Proyek OOP Python — Kelompok B ITB VINUS Bogor':^{self.lebar_layar}}")
        self.garis("=")
        print("  [1] Mulai Petualangan Baru (Pilih Kelas Hero)")
        print("  [2] Lihat Papan Skor Tertinggi (Highscore)")
        print("  [3] Panduan & Konsep OOP Game")
        print("  [4] Keluar")
        self.garis("-")
        return input("Pilih menu (1-4): ").strip()

    def tampilkan_pilih_kelas(self) -> str:
        print("\nPilih Kelas Karakter Hero:")
        print("  [1] Ksatria  (HP 140 | ATK 22 | Jurus: Shield Bash + Peluang Stun)")
        print("  [2] Penyihir (HP 105 | ATK 26 | Jurus: Meteor Burn + Luka Bakar)")
        print("  [3] Assassin (HP 110 | ATK 25 | Jurus: Shadow Strike + 28% Dodge)")
        return input("Masukkan pilihan kelas (1-3, default 1): ").strip() or "1"

    def tampilkan_status(self, player, monster, score_mgr, ronde: int) -> None:
        print()
        self.garis("=")
        header = f"STAGE {score_mgr.level} | RONDE {ronde} | SKOR: {score_mgr.get_skor()} | GOLD: {player.gold}"
        print(f"{header:^{self.lebar_layar}}")
        self.garis("-")
        print(f"HERO    : {player.nama} [{player.kelas_hero}]")
        print(f"  HP    : {self.buat_bar(player.get_hp(), player.get_max_hp())}")
        print(
            f"  Mana  : {self.buat_bar(player.mana, player.max_mana)} | "
            f"Potion: {player.potion_count}x | Super: {player.super_potion_count}x"
        )
        print()
        rage_tag = " [RAGE MODE!]" if getattr(monster, "rage_mode", False) else ""
        print(f"MUSUH   : {monster.nama} [{monster.tipe_monster}]{rage_tag}")
        print(f"  HP    : {self.buat_bar(monster.get_hp(), monster.get_max_hp())}")
        self.garis("-")

    def tampilkan_aksi_pemain(self, player) -> str:
        print("Pilih Aksi Giliranmu:")
        print("  [1] Serangan Dasar    (Damage Normal + Pulihkan Mana)")
        print(f"  [2] {player.nama_jurus:<17} (Butuh {player.biaya_jurus} Mana)")
        print("  [3] Minum Potion      (Pulihkan HP)")
        print("  [4] Guard & Fokus     (Tahan 60% Damage + Pulihkan 20 Mana)")
        return input("Masukkan pilihan (1-4): ").strip()

    def tampilkan_toko(self, player, katalog: list) -> str:
        print()
        self.garis("=")
        print(f"{'ARMORY SHOP — UPGRADE PERALATAN ANTAR-STAGE':^{self.lebar_layar}}")
        print(f"Gold Kamu: {player.gold} G | ATK: {player.get_attack_power()} | Max HP: {player.get_max_hp()}")
        self.garis("-")
        for item in katalog:
            print(f"  [{item['kode']}] {item['nama']:<34} - {item['harga']} Gold")
        print("  [0] Lanjut ke Stage Berikutnya")
        self.garis("-")
        return input("Pilih item yang ingin dibeli (0-4): ").strip()

    def tampilkan_pesan(self, teks: str) -> None:
        print(f"  >> {teks}")

    def tampilkan_highscore(self, daftar_skor: list) -> None:
        print()
        self.garis("=")
        print(f"{'TOP 5 HIGHSCORE — BATTLE MONSTER ARENA':^{self.lebar_layar}}")
        self.garis("=")
        if not daftar_skor:
            print("  Belum ada catatan skor.")
        else:
            print(f"{'No':<4} {'Nama Hero':<16} {'Kelas':<10} {'Skor':<7} {'Stage':<7} {'Status':<10}")
            self.garis("-")
            for idx, item in enumerate(daftar_skor, start=1):
                print(
                    f"{idx:<4} {item['nama'][:15]:<16} {item.get('kelas', 'Ksatria'):<10} "
                    f"{item['skor']:<7} Stg-{item['stage']:<3} {item['status']:<10}"
                )
        self.garis("=")
        input("Tekan ENTER untuk kembali ke menu utama...")

    def tampilkan_panduan(self) -> None:
        print()
        self.garis("=")
        print(f"{'PANDUAN PERMAINAN & ARSITEKTUR OOP V2':^{self.lebar_layar}}")
        self.garis("=")
        print("Fitur Utama V2:")
        print("  1. Multi-Class Hero: Ksatria (Stun), Penyihir (Burn), & Assassin (Dodge).")
        print("  2. Taktik Pertarungan: Serangan Dasar, Jurus Spesial, Potion, & Guard & Fokus.")
        print("  3. Armory Shop: Belanja peningkatan ATK, Max HP, Super Potion, & Max Mana.")
        print("  4. Boss Phase 2: Ignis Naga Api masuk Rage Mode saat HP <= 50%.")
        self.garis("=")
        input("Tekan ENTER untuk kembali ke menu utama...")

    def tampilkan_game_over(self, menang: bool, player, score_mgr) -> None:
        print()
        self.garis("=")
        judul_akhir = "SELAMAT! KAMU MENAKLUKKAN ARENA!" if menang else "GAME OVER — HERO TELAH GUGUR"
        print(f"{judul_akhir:^{self.lebar_layar}}")
        self.garis("=")
        print(f"  Nama & Kelas Hero  : {player.nama} [{player.kelas_hero}]")
        print(f"  Monster Dikalahkan : {score_mgr.monster_dikalahkan} / 3")
        print(f"  Total Skor Akhir   : {score_mgr.get_skor()} Poin")
        self.garis("=")