"""
Modul: ui/interface.py
Penanggung Jawab: Itsna Najmiatun Nafisah (2021912025015) & Selviana Putri (2021912025032)
Konsep OOP: Abstraction & Dual-Mode Interface (Terminal/CLI & Tkinter GUI)
"""


class GameUI:
    """Mengatur tampilan antarmuka pengguna berbasis Terminal/CLI."""

    def __init__(self, judul_game: str = "BATTLE MONSTER ARENA", lebar_layar: int = 62):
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
        print("  [1] Mulai Petualangan Baru")
        print("  [2] Lihat Papan Skor Tertinggi (Highscore)")
        print("  [3] Panduan & Konsep OOP Game")
        print("  [4] Keluar")
        self.garis("-")
        return input("Pilih menu (1-4): ").strip()

    def tampilkan_status(self, player, monster, score_mgr, ronde: int) -> None:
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
        print("Pilih Aksi Giliranmu:")
        print("  [1] Serangan Pedang   (Damage Normal + Pulihkan 10 Mana)")
        print("  [2] Slash Nova        (Damage 1.8x — Butuh 30 Mana)")
        print("  [3] Minum Potion      (Pulihkan +40 HP)")
        return input("Masukkan pilihan (1-3): ").strip()

    def tampilkan_pesan(self, teks: str) -> None:
        print(f"  >> {teks}")

    def tampilkan_highscore(self, daftar_skor: list) -> None:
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
        print("  - GameUI       : Mengatur tampilan Terminal/CLI & Tkinter GUI.")
        print("  - BattleGame   : Mengoordinasikan objek (Composition) & game loop.")
        self.garis("=")
        input("Tekan ENTER untuk kembali ke menu utama...")

    def tampilkan_game_over(self, menang: bool, player, score_mgr) -> None:
        print()
        self.garis("=")
        judul_akhir = "SELAMAT! KAMU MENAKLUKKAN ARENA!" if menang else "GAME OVER — HERO TELAH GUGUR"
        print(f"{judul_akhir:^{self.lebar_layar}}")
        self.garis("=")
        print(f"  Nama Petarung      : {player.nama}")
        print(f"  Monster Dikalahkan : {score_mgr.monster_dikalahkan} / 3")
        print(f"  Total Skor Akhir   : {score_mgr.get_skor()} Poin")
        self.garis("=")


class TkinterGameUI:
    """Antarmuka Grafis (GUI) berbasis Tkinter yang terhubung langsung ke BattleGame."""

    def __init__(self, game_engine):
        import tkinter as tk
        from tkinter import messagebox

        self.tk = tk
        self.messagebox = messagebox
        self.game = game_engine
        self.root = tk.Tk()
        self.root.title("BATTLE MONSTER ARENA — OOP PYTHON (TKINTER GUI)")
        self.root.geometry("820x560")
        self.root.configure(bg="#0F172A")

        self.container = tk.Frame(self.root, bg="#0F172A")
        self.container.pack(fill="both", expand=True, padx=16, pady=14)
        self.tampilkan_menu_gui()

    def jalankan(self) -> None:
        self.root.mainloop()

    def _clear(self) -> None:
        for w in self.container.winfo_children():
            w.destroy()

    def _btn(self, parent, text, cmd, bg, width=26):
        return self.tk.Button(
            parent, text=text, command=cmd, bg=bg, fg="white",
            font=("Segoe UI", 10, "bold"), relief="flat", cursor="hand2", width=width, pady=8
        )

    def tampilkan_menu_gui(self) -> None:
        self._clear()
        tk = self.tk
        tk.Label(self.container, text="BATTLE MONSTER ARENA", font=("Segoe UI", 22, "bold"), fg="#F59E0B", bg="#0F172A").pack(pady=(24, 4))
        tk.Label(self.container, text="Proyek OOP Python — Kelompok B ITB VINUS Bogor", font=("Segoe UI", 10), fg="#94A3B8", bg="#0F172A").pack(pady=(0, 18))

        card = tk.Frame(self.container, bg="#1E293B", padx=30, pady=24)
        card.pack(pady=8)

        tk.Label(card, text="Masukkan Nama Hero:", font=("Segoe UI", 10, "bold"), fg="#F8FAFC", bg="#1E293B").pack(anchor="w")
        entry_nama = tk.Entry(card, font=("Segoe UI", 11), bg="#0F172A", fg="white", insertbackground="white", relief="flat", width=28)
        entry_nama.insert(0, "Ksatria Vinus")
        entry_nama.pack(pady=(4, 14), ipady=4)

        self._btn(card, "Mulai Pertarungan", lambda: self.mulai_battle_gui(entry_nama.get()), "#16A34A").pack(pady=5)
        self._btn(card, "Lihat Top 5 Highscore", self.tampilkan_highscore_gui, "#0284C7").pack(pady=5)
        self._btn(card, "Keluar", self.root.quit, "#DC2626").pack(pady=5)

    def mulai_battle_gui(self, nama_hero: str) -> None:
        self.game.inisialisasi_sesi(nama_hero)
        self.indeks_stage = 0
        self.ronde = 1
        self.tampilkan_arena_gui()

    def tampilkan_arena_gui(self) -> None:
        self._clear()
        tk = self.tk
        p = self.game.player
        m = self.game.daftar_monster[self.indeks_stage]
        s = self.game.score_mgr

        header = tk.Label(
            self.container,
            text=f"STAGE {s.level} / 3  |  RONDE {self.ronde}  |  SKOR: {s.get_skor()}",
            font=("Segoe UI", 12, "bold"), fg="#F59E0B", bg="#1E293B", pady=8
        )
        header.pack(fill="x", pady=(0, 10))

        cards = tk.Frame(self.container, bg="#0F172A")
        cards.pack(fill="x", pady=4)
        cards.columnconfigure(0, weight=1)
        cards.columnconfigure(1, weight=1)

        # Kartu Player
        c_hero = tk.Frame(cards, bg="#1E293B", padx=16, pady=12)
        c_hero.grid(row=0, column=0, padx=(0, 6), sticky="nsew")
        tk.Label(c_hero, text=f"HERO: {p.nama}", font=("Segoe UI", 13, "bold"), fg="#38BDF8", bg="#1E293B").pack(anchor="w")
        tk.Label(c_hero, text=f"HP: {p.get_hp()} / {p.get_max_hp()}", font=("Consolas", 11, "bold"), fg="#4ADE80", bg="#1E293B").pack(anchor="w", pady=2)
        tk.Label(c_hero, text=f"Mana: {p.mana} / {p.max_mana}  |  Potion: {p.potion_count}x", font=("Consolas", 10), fg="#CBD5E1", bg="#1E293B").pack(anchor="w")

        # Kartu Monster
        c_mon = tk.Frame(cards, bg="#1E293B", padx=16, pady=12)
        c_mon.grid(row=0, column=1, padx=(6, 0), sticky="nsew")
        tk.Label(c_mon, text=f"MUSUH: {m.nama}", font=("Segoe UI", 13, "bold"), fg="#F87171", bg="#1E293B").pack(anchor="w")
        tk.Label(c_mon, text=f"HP: {m.get_hp()} / {m.get_max_hp()}", font=("Consolas", 11, "bold"), fg="#FCA5A5", bg="#1E293B").pack(anchor="w", pady=2)
        tk.Label(c_mon, text=f"Tipe: {m.tipe_monster}", font=("Consolas", 10), fg="#CBD5E1", bg="#1E293B").pack(anchor="w")

        # Log Pertarungan
        self.log_box = tk.Text(self.container, height=11, bg="#0B1120", fg="#F8FAFC", font=("Consolas", 10), relief="flat", padx=10, pady=8)
        self.log_box.pack(fill="both", expand=True, pady=10)
        if hasattr(self, "riwayat_log"):
            for baris in self.riwayat_log:
                self.log_box.insert("end", baris + "\n")
        else:
            self.riwayat_log = [f">> Pertarungan melawan {m.nama} dimulai!"]
            self.log_box.insert("end", self.riwayat_log[0] + "\n")
        self.log_box.see("end")
        self.log_box.config(state="disabled")

        # Tombol Aksi
        btn_bar = tk.Frame(self.container, bg="#1E293B", padx=10, pady=10)
        btn_bar.pack(fill="x")
        for i in range(4):
            btn_bar.columnconfigure(i, weight=1)

        self._btn(btn_bar, "Serangan Pedang", lambda: self._aksi_gui("1"), "#0284C7", width=16).grid(row=0, column=0, padx=4)
        self._btn(btn_bar, "Slash Nova (30 Mana)", lambda: self._aksi_gui("2"), "#7C3AED", width=18).grid(row=0, column=1, padx=4)
        self._btn(btn_bar, f"Potion ({p.potion_count}x)", lambda: self._aksi_gui("3"), "#16A34A", width=15).grid(row=0, column=2, padx=4)
        self._btn(btn_bar, "Menu Utama", self.tampilkan_menu_gui, "#475569", width=13).grid(row=0, column=3, padx=4)

    def _aksi_gui(self, kode: str) -> None:
        p = self.game.player
        m = self.game.daftar_monster[self.indeks_stage]

        if kode == "1":
            res = p.serang(m)
        elif kode == "2":
            res = p.jurus_spesial(m)
            if not res["berhasil"]:
                self.messagebox.showwarning("Mana Kurang", res["pesan"])
                return
        else:
            res = p.gunakan_potion()
            if not res["berhasil"]:
                self.messagebox.showwarning("Potion Habis", res["pesan"])
                return

        self.riwayat_log.append(f"[Ronde {self.ronde}] {res['pesan']}")

        if not m.is_alive():
            self.game.score_mgr.tambah_skor(m.poin_hadiah)
            self.riwayat_log.append(f">> {m.nama} dikalahkan! (+{m.poin_hadiah} Poin)")
            if self.indeks_stage < len(self.game.daftar_monster) - 1:
                self.game.score_mgr.naik_level()
                pulih = p.pulihkan_hp(25)
                p.potion_count += 1
                self.indeks_stage += 1
                self.ronde = 1
                next_m = self.game.daftar_monster[self.indeks_stage]
                self.riwayat_log.append(f">> STAGE CLEAR! (+{pulih} HP & +1 Potion). Lawan berikutnya: {next_m.nama}!")
                self.tampilkan_arena_gui()
                return
            else:
                self.game.score_mgr.monster_dikalahkan += 1
                self.game.score_mgr.simpan_highscore(p.nama, "MENANG")
                self.messagebox.showinfo("MENANG!", f"Selamat {p.nama}! Seluruh monster dikalahkan!\nSkor Akhir: {self.game.score_mgr.get_skor()}")
                self.riwayat_log = []
                self.tampilkan_menu_gui()
                return

        res_m = m.serang(p)
        self.riwayat_log.append(f"[Ronde {self.ronde}] {res_m['pesan']}")

        if not p.is_alive():
            self.game.score_mgr.simpan_highscore(p.nama, "GAME OVER")
            self.messagebox.showerror("GAME OVER", f"{p.nama} telah gugur di arena!\nSkor Akhir: {self.game.score_mgr.get_skor()}")
            self.riwayat_log = []
            self.tampilkan_menu_gui()
            return

        self.ronde += 1
        self.tampilkan_arena_gui()

    def tampilkan_highscore_gui(self) -> None:
        self._clear()
        tk = self.tk
        tk.Label(self.container, text="TOP 5 HIGHSCORE — BATTLE MONSTER ARENA", font=("Segoe UI", 16, "bold"), fg="#F59E0B", bg="#0F172A").pack(pady=(16, 12))
        box = tk.Frame(self.container, bg="#1E293B", padx=20, pady=16)
        box.pack(fill="x", padx=30)

        skor_list = self.game.score_mgr.muat_highscore()
        if not skor_list:
            tk.Label(box, text="Belum ada data skor.", fg="#94A3B8", bg="#1E293B").pack()
        else:
            for idx, item in enumerate(skor_list, 1):
                teks = f"#{idx}  {item['nama']:<16} | Skor: {item['skor']:<5} | Stage {item['stage']} | {item['status']}"
                tk.Label(box, text=teks, font=("Consolas", 10), fg="#F8FAFC", bg="#1E293B", anchor="w").pack(fill="x", pady=3)

        self._btn(self.container, "Kembali ke Menu", self.tampilkan_menu_gui, "#475569", width=22).pack(pady=18)
