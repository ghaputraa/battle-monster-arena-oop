"""
Modul: ui/interface.py
Penanggung Jawab: Itsna Najmiatun Nafisah (2021912025015) & Selviana Putri (2021912025032)
Konsep OOP: Abstraction & Dual-Mode Interface (Terminal/CLI & Visual 2D Canvas Tkinter GUI)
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
        print("  - GameUI       : Mengatur tampilan Terminal/CLI & Visual Tkinter GUI.")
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
    """Antarmuka Grafis 2D Visual (Canvas Arena + Animasi Serangan) berbasis Tkinter."""

    def __init__(self, game_engine):
        import tkinter as tk
        from tkinter import messagebox

        self.tk = tk
        self.messagebox = messagebox
        self.game = game_engine
        self.root = tk.Tk()
        self.root.title("BATTLE MONSTER ARENA — VISUAL 2D OOP PYTHON")
        self.root.geometry("880x620")
        self.root.configure(bg="#090D16")

        self.container = tk.Frame(self.root, bg="#090D16")
        self.container.pack(fill="both", expand=True, padx=14, pady=12)

        self.sedang_animasi = False
        self.riwayat_log = []
        self.tampilkan_menu_gui()

    def jalankan(self) -> None:
        self.root.mainloop()

    def _clear(self) -> None:
        for w in self.container.winfo_children():
            w.destroy()

    def _btn(self, parent, text, cmd, bg, width=22, pady=8):
        return self.tk.Button(
            parent, text=text, command=cmd, bg=bg, fg="white",
            activebackground=bg, activeforeground="white",
            font=("Segoe UI", 10, "bold"), relief="flat", cursor="hand2", width=width, pady=pady
        )

    # =========================================================================
    # MENU UTAMA VISUAL
    # =========================================================================
    def tampilkan_menu_gui(self) -> None:
        self._clear()
        tk = self.tk

        banner = tk.Canvas(self.container, height=170, bg="#0F172A", highlightthickness=1, highlightbackground="#1E293B")
        banner.pack(fill="x", pady=(6, 16))
        banner.update_idletasks()
        w = 840
        banner.create_oval(680, 15, 750, 85, fill="#FEF08A", outline="")
        banner.create_polygon(0, 170, 140, 80, 300, 170, fill="#1E293B", outline="")
        banner.create_polygon(220, 170, 420, 65, 620, 170, fill="#162032", outline="")
        banner.create_polygon(520, 170, 700, 85, 880, 170, fill="#1E293B", outline="")
        banner.create_text(w // 2, 68, text="⚔️ BATTLE MONSTER ARENA ⚔️", font=("Segoe UI", 24, "bold"), fill="#F59E0B")
        banner.create_text(w // 2, 108, text="Visual 2D Turn-Based RPG — Proyek OOP Kelompok B ITB VINUS Bogor", font=("Segoe UI", 11), fill="#CBD5E1")

        card = tk.Frame(self.container, bg="#111827", padx=36, pady=24, highlightbackground="#334155", highlightthickness=1)
        card.pack(pady=8)

        tk.Label(card, text="NAMA KARAKTER HERO:", font=("Segoe UI", 10, "bold"), fg="#38BDF8", bg="#111827").pack(anchor="w")
        entry_nama = tk.Entry(card, font=("Segoe UI", 12, "bold"), bg="#090D16", fg="#F8FAFC", insertbackground="white", relief="flat", width=30)
        entry_nama.insert(0, "Ksatria Vinus")
        entry_nama.pack(pady=(6, 16), ipady=6)

        self._btn(card, "▶  MASUK KE ARENA PERTARUNGAN", lambda: self.mulai_battle_gui(entry_nama.get()), "#16A34A", width=30, pady=10).pack(pady=6)
        self._btn(card, "🏆  PAPAN SKOR TERTINGGI (TOP 5)", self.tampilkan_highscore_gui, "#0284C7", width=30, pady=10).pack(pady=6)
        self._btn(card, "✖  KELUAR GAME", self.root.quit, "#DC2626", width=30, pady=10).pack(pady=6)

    def mulai_battle_gui(self, nama_hero: str) -> None:
        self.game.inisialisasi_sesi(nama_hero)
        self.indeks_stage = 0
        self.ronde = 1
        self.sedang_animasi = False
        m = self.game.daftar_monster[0]
        self.riwayat_log = [f"⚔️ Stage 1 dimulai! {self.game.player.nama} berhadapan dengan {m.nama}!"]
        self.bangun_layar_arena()

    # =========================================================================
    # ARENA 2D VISUAL & ANIMASI
    # =========================================================================
    def bangun_layar_arena(self) -> None:
        self._clear()
        tk = self.tk

        # Top HUD Bar
        hud = tk.Frame(self.container, bg="#111827", padx=14, pady=8, highlightbackground="#1E293B", highlightthickness=1)
        hud.pack(fill="x", pady=(0, 8))

        self.lbl_hud = tk.Label(hud, text="", font=("Segoe UI", 12, "bold"), fg="#F59E0B", bg="#111827")
        self.lbl_hud.pack(side="left")

        tk.Button(
            hud, text="🏠 Menu Utama", command=self.tampilkan_menu_gui,
            bg="#334155", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", padx=10, cursor="hand2"
        ).pack(side="right")

        # Kanvas Visual Arena 2D
        self.canvas = tk.Canvas(self.container, height=295, bg="#0F172A", highlightthickness=2, highlightbackground="#334155")
        self.canvas.pack(fill="x", pady=(0, 8))

        # Log Pertarungan Ringkas
        log_frame = tk.Frame(self.container, bg="#111827", padx=10, pady=6)
        log_frame.pack(fill="both", expand=True, pady=(0, 8))

        self.log_box = tk.Text(log_frame, height=5, bg="#070B12", fg="#E2E8F0", font=("Consolas", 10), relief="flat", padx=8, pady=6)
        self.log_box.pack(fill="both", expand=True)
        self.log_box.tag_configure("hero", foreground="#38BDF8")
        self.log_box.tag_configure("monster", foreground="#FCA5A5")
        self.log_box.tag_configure("system", foreground="#4ADE80", font=("Consolas", 10, "bold"))

        # Panel Tombol Aksi
        btn_bar = tk.Frame(self.container, bg="#111827", padx=10, pady=10)
        btn_bar.pack(fill="x")
        for i in range(3):
            btn_bar.columnconfigure(i, weight=1)

        self.btn_attack = self._btn(btn_bar, "⚔️ Serangan Pedang (+10 Mana)", lambda: self.eksekusi_giliran("1"), "#0284C7", width=24, pady=10)
        self.btn_attack.grid(row=0, column=0, padx=5, sticky="ew")

        self.btn_skill = self._btn(btn_bar, "🔥 Slash Nova (30 Mana)", lambda: self.eksekusi_giliran("2"), "#7C3AED", width=24, pady=10)
        self.btn_skill.grid(row=0, column=1, padx=5, sticky="ew")

        self.btn_potion = self._btn(btn_bar, "🧪 Minum Potion (+40 HP)", lambda: self.eksekusi_giliran("3"), "#16A34A", width=24, pady=10)
        self.btn_potion.grid(row=0, column=2, padx=5, sticky="ew")

        self.gambar_scene(hero_offset=0, monster_offset=0)
        self.perbarui_hud_dan_log()

    def _gambar_latar_arena(self, w: int, h: int) -> None:
        c = self.canvas
        # Langit malam bertingkat & bulan purnama
        c.create_rectangle(0, 0, w, 215, fill="#0B132B", outline="")
        c.create_oval(w - 130, 22, w - 72, 80, fill="#FEF08A", outline="#FDE047", width=2)
        # Bintang-bintang
        for sx, sy in [(80, 35), (190, 55), (310, 28), (440, 48), (560, 30), (650, 62)]:
            c.create_oval(sx, sy, sx + 3, sy + 3, fill="#E2E8F0", outline="")
        # Pegunungan latar
        c.create_polygon(0, 215, 130, 115, 280, 215, fill="#1C2541", outline="")
        c.create_polygon(210, 215, 420, 95, 630, 215, fill="#16213E", outline="")
        c.create_polygon(520, 215, 710, 120, w, 215, fill="#1C2541", outline="")
        # Lantai batu arena
        c.create_rectangle(0, 215, w, h, fill="#1E293B", outline="#475569", width=2)
        c.create_line(0, 245, w, 245, fill="#334155", dash=(6, 4))

    def _gambar_bar_kanvas(self, x: int, y: int, lebar: int, nilai: int, maks: int, warna_utama: str, label: str) -> None:
        c = self.canvas
        rasio = max(0.0, min(1.0, nilai / maks)) if maks > 0 else 0
        c.create_rectangle(x, y, x + lebar, y + 16, fill="#090D16", outline="#64748B", width=1)
        if rasio > 0:
            c.create_rectangle(x + 1, y + 1, x + int((lebar - 1) * rasio), y + 15, fill=warna_utama, outline="")
        c.create_text(x + lebar // 2, y + 8, text=f"{label}: {nilai}/{maks}", fill="white", font=("Segoe UI", 8, "bold"))

    def _gambar_hero_sprite(self, cx: int, cy: int) -> None:
        c = self.canvas
        # Bayangan kaki
        c.create_oval(cx - 35, cy + 52, cx + 35, cy + 66, fill="#090D16", outline="")
        # Jubah merah
        c.create_polygon(cx - 18, cy - 10, cx - 38, cy + 52, cx - 5, cy + 48, fill="#DC2626", outline="")
        # Kaki & sepatu baja
        c.create_rectangle(cx - 16, cy + 25, cx - 4, cy + 56, fill="#475569", outline="#1E293B")
        c.create_rectangle(cx + 4, cy + 25, cx + 16, cy + 56, fill="#475569", outline="#1E293B")
        # Badan zirah biru
        c.create_rectangle(cx - 20, cy - 15, cx + 20, cy + 28, fill="#0284C7", outline="#38BDF8", width=2)
        # Perisai di tangan kiri
        c.create_oval(cx - 32, cy - 8, cx - 10, cy + 24, fill="#1E3A8A", outline="#F59E0B", width=2)
        # Kepala & Helm Ksatria
        c.create_oval(cx - 16, cy - 46, cx + 16, cy - 14, fill="#94A3B8", outline="#E2E8F0", width=2)
        c.create_rectangle(cx - 6, cy - 33, cx + 14, cy - 27, fill="#0F172A", outline="")  # Visor helm
        c.create_polygon(cx - 6, cy - 46, cx, cy - 62, cx + 8, cy - 46, fill="#F59E0B", outline="")  # Jambul emas
        # Pedang bercahaya di tangan kanan
        c.create_line(cx + 22, cy + 12, cx + 56, cy - 34, fill="#38BDF8", width=5)
        c.create_line(cx + 22, cy + 12, cx + 56, cy - 34, fill="#FFFFFF", width=2)
        c.create_line(cx + 15, cy + 4, cx + 30, cy + 16, fill="#F59E0B", width=4)

    def _gambar_monster_sprite(self, cx: int, cy: int, nama_monster: str) -> None:
        c = self.canvas
        c.create_oval(cx - 45, cy + 52, cx + 45, cy + 68, fill="#090D16", outline="")

        if "Goblin" in nama_monster:
            # Tubuh Goblin Hijau
            c.create_oval(cx - 26, cy - 12, cx + 26, cy + 48, fill="#15803D", outline="#4ADE80", width=2)
            c.create_oval(cx - 22, cy - 46, cx + 22, cy - 6, fill="#16A34A", outline="#4ADE80", width=2)
            # Telinga runcing & mata merah
            c.create_polygon(cx - 20, cy - 32, cx - 44, cy - 42, cx - 22, cy - 20, fill="#16A34A", outline="")
            c.create_polygon(cx + 20, cy - 32, cx + 44, cy - 42, cx + 22, cy - 20, fill="#16A34A", outline="")
            c.create_oval(cx - 12, cy - 32, cx - 4, cy - 24, fill="#EF4444", outline="")
            c.create_oval(cx + 4, cy - 32, cx + 12, cy - 24, fill="#EF4444", outline="")
            # Gada kayu berduri
            c.create_line(cx - 24, cy + 14, cx - 54, cy - 22, fill="#92400E", width=8)
        elif "Orc" in nama_monster:
            # Tubuh Orc Raksasa Ungu/Abu
            c.create_rectangle(cx - 34, cy - 18, cx + 34, cy + 52, fill="#4C1D95", outline="#A855F7", width=2)
            c.create_oval(cx - 24, cy - 52, cx + 24, cy - 12, fill="#581C87", outline="#C084FC", width=2)
            # Taring putih & mata menyala
            c.create_polygon(cx - 14, cy - 18, cx - 10, cy - 28, cx - 6, cy - 18, fill="white", outline="")
            c.create_polygon(cx + 6, cy - 18, cx + 10, cy - 28, cx + 14, cy - 18, fill="white", outline="")
            c.create_oval(cx - 13, cy - 38, cx - 5, cy - 30, fill="#FACC15", outline="")
            c.create_oval(cx + 5, cy - 38, cx + 13, cy - 30, fill="#FACC15", outline="")
            # Kapak perang besar
            c.create_line(cx - 32, cy + 22, cx - 62, cy - 32, fill="#CBD5E1", width=6)
            c.create_polygon(cx - 62, cy - 32, cx - 82, cy - 16, cx - 52, cy - 8, fill="#94A3B8", outline="white")
        else:
            # BOSS Ignis Naga Api
            # Sayap naga
            c.create_polygon(cx, cy - 10, cx + 78, cy - 68, cx + 56, cy + 18, fill="#991B1B", outline="#F87171", width=2)
            c.create_polygon(cx - 10, cy - 10, cx - 65, cy - 60, cx - 45, cy + 10, fill="#7F1D1D", outline="#F87171", width=2)
            # Badan & Kepala Naga
            c.create_oval(cx - 36, cy - 16, cx + 38, cy + 54, fill="#DC2626", outline="#F59E0B", width=2)
            c.create_oval(cx - 28, cy - 56, cx + 24, cy - 12, fill="#B91C1C", outline="#F59E0B", width=2)
            # Tanduk Emas & Mata Api
            c.create_polygon(cx - 12, cy - 52, cx - 22, cy - 78, cx - 2, cy - 54, fill="#F59E0B", outline="")
            c.create_polygon(cx + 6, cy - 52, cx + 18, cy - 78, cx + 16, cy - 54, fill="#F59E0B", outline="")
            c.create_oval(cx - 16, cy - 40, cx - 6, cy - 30, fill="#FEF08A", outline="")

    def gambar_scene(self, hero_offset: int = 0, monster_offset: int = 0, efek_proyektil=None, teks_melayang=None) -> None:
        self.canvas.update_idletasks()
        w = max(840, self.canvas.winfo_width())
        h = 295
        self.canvas.delete("all")
        self._gambar_latar_arena(w, h)

        p = self.game.player
        m = self.game.daftar_monster[self.indeks_stage]

        hero_x = 185 + hero_offset
        monster_x = (w - 195) + monster_offset
        base_y = 175

        # Gambar karakter
        self._gambar_hero_sprite(hero_x, base_y)
        self._gambar_monster_sprite(monster_x, base_y, m.nama)

        # Panel Bar Status di atas kepala masing-masing
        self.canvas.create_text(185, 24, text=f"🦸 {p.nama}", fill="#38BDF8", font=("Segoe UI", 11, "bold"))
        hp_warna = "#22C55E" if p.get_hp() > p.get_max_hp() * 0.35 else "#EF4444"
        self._gambar_bar_kanvas(95, 38, 180, p.get_hp(), p.get_max_hp(), hp_warna, "HP")
        self._gambar_bar_kanvas(95, 58, 180, p.mana, p.max_mana, "#3B82F6", "MANA")

        self.canvas.create_text(w - 195, 24, text=f"👹 {m.nama} [{m.tipe_monster}]", fill="#F87171", font=("Segoe UI", 11, "bold"))
        self._gambar_bar_kanvas(w - 285, 38, 180, m.get_hp(), m.get_max_hp(), "#EF4444", "HP MUSUH")

        # Efek proyektil / ledakan serangan
        if efek_proyektil:
            px, py, warna_efek, radius = efek_proyektil
            self.canvas.create_oval(px - radius, py - radius, px + radius, py + radius, fill=warna_efek, outline="white", width=2)

        # Angka damage / heal melayang
        if teks_melayang:
            tx, ty, teks_str, warna_teks = teks_melayang
            self.canvas.create_text(tx, ty, text=teks_str, fill=warna_teks, font=("Segoe UI", 16, "bold"))

    def perbarui_hud_dan_log(self) -> None:
        p = self.game.player
        s = self.game.score_mgr
        self.lbl_hud.config(
            text=f"STAGE {s.level} / 3   |   RONDE {self.ronde}   |   SKOR: {s.get_skor()} POIN   |   POTION: {p.potion_count}x"
        )
        self.btn_potion.config(text=f"🧪 Minum Potion ({p.potion_count}x)")
        self.btn_skill.config(
            text=f"🔥 Slash Nova (30 Mana)",
            state="normal" if p.mana >= 30 else "disabled"
        )

        self.log_box.config(state="normal")
        self.log_box.delete("1.0", "end")
        for baris in self.riwayat_log[-6:]:
            tag = "system" if baris.startswith(">>") or baris.startswith("⚔️") else ("monster" if "menyerang" in baris or "CRITICAL" in baris else "hero")
            self.log_box.insert("end", baris + "\n", tag)
        self.log_box.see("end")
        self.log_box.config(state="disabled")

    def _set_tombol_aktif(self, aktif: bool) -> None:
        st = "normal" if aktif else "disabled"
        self.btn_attack.config(state=st)
        self.btn_potion.config(state=st)
        if aktif and self.game.player.mana >= 30:
            self.btn_skill.config(state="normal")
        else:
            self.btn_skill.config(state="disabled")

    # =========================================================================
    # ALUR GILIRAN DENGAN ANIMASI BERTAHAP
    # =========================================================================
    def eksekusi_giliran(self, kode: str) -> None:
        if self.sedang_animasi:
            return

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

        self.sedang_animasi = True
        self._set_tombol_aktif(False)
        self.riwayat_log.append(f"[Ronde {self.ronde}] {res['pesan']}")

        w = max(840, self.canvas.winfo_width())
        if kode == "1":
            # Animasi Hero maju menebas
            self.gambar_scene(hero_offset=110, monster_offset=12, efek_proyektil=(w - 225, 165, "#38BDF8", 24), teks_melayang=(w - 195, 105, f"-{res.get('damage', 0)} DMG", "#38BDF8"))
        elif kode == "2":
            # Animasi Slash Nova ungu
            self.gambar_scene(hero_offset=45, monster_offset=18, efek_proyektil=(w - 205, 165, "#A855F7", 42), teks_melayang=(w - 195, 95, f"-{res.get('damage', 0)} NOVA!", "#E879F9"))
        else:
            # Animasi Heal Potion hijau
            self.gambar_scene(hero_offset=0, monster_offset=0, efek_proyektil=(185, 165, "#22C55E", 32), teks_melayang=(185, 100, f"+{res.get('heal', 40)} HP", "#4ADE80"))

        self.perbarui_hud_dan_log()
        self.root.after(650, lambda: self._lanjut_setelah_aksi_pemain(m))

    def _lanjut_setelah_aksi_pemain(self, m) -> None:
        p = self.game.player
        self.gambar_scene(hero_offset=0, monster_offset=0)

        if not m.is_alive():
            self.game.score_mgr.tambah_skor(m.poin_hadiah)
            self.riwayat_log.append(f">> {m.nama} telah dikalahkan! (+{m.poin_hadiah} Poin)")
            if self.indeks_stage < len(self.game.daftar_monster) - 1:
                self.game.score_mgr.naik_level()
                pulih = p.pulihkan_hp(25)
                p.potion_count += 1
                self.indeks_stage += 1
                self.ronde = 1
                next_m = self.game.daftar_monster[self.indeks_stage]
                self.riwayat_log.append(f">> STAGE CLEAR! (+{pulih} HP & +1 Potion). Lawan berikutnya: {next_m.nama}!")
                self.sedang_animasi = False
                self.gambar_scene()
                self.perbarui_hud_dan_log()
                self._set_tombol_aktif(True)
                return
            else:
                self.game.score_mgr.monster_dikalahkan += 1
                self.game.score_mgr.simpan_highscore(p.nama, "MENANG")
                self.perbarui_hud_dan_log()
                self.messagebox.showinfo("🏆 MENANG!", f"Selamat {p.nama}! Seluruh monster dikalahkan!\nSkor Akhir: {self.game.score_mgr.get_skor()} Poin")
                self.tampilkan_menu_gui()
                return

        # Giliran serangan monster dengan animasi
        res_m = m.serang(p)
        self.riwayat_log.append(f"[Ronde {self.ronde}] {res_m['pesan']}")
        warna_serang = "#EF4444" if res_m.get("is_crit") else "#F97316"
        label_dmg = f"-{res_m.get('damage', 0)} CRIT!" if res_m.get("is_crit") else f"-{res_m.get('damage', 0)} DMG"

        self.gambar_scene(hero_offset=-14, monster_offset=-110, efek_proyektil=(205, 165, warna_serang, 28), teks_melayang=(185, 100, label_dmg, warna_serang))
        self.perbarui_hud_dan_log()

        self.root.after(650, self._selesai_ronde)

    def _selesai_ronde(self) -> None:
        p = self.game.player
        self.gambar_scene(hero_offset=0, monster_offset=0)

        if not p.is_alive():
            self.game.score_mgr.simpan_highscore(p.nama, "GAME OVER")
            self.messagebox.showerror("💀 GAME OVER", f"{p.nama} telah gugur di arena!\nSkor Akhir: {self.game.score_mgr.get_skor()} Poin")
            self.tampilkan_menu_gui()
            return

        self.ronde += 1
        self.sedang_animasi = False
        self.perbarui_hud_dan_log()
        self._set_tombol_aktif(True)

    # =========================================================================
    # LAYAR HIGHSCORE
    # =========================================================================
    def tampilkan_highscore_gui(self) -> None:
        self._clear()
        tk = self.tk
        tk.Label(self.container, text="🏆 TOP 5 HIGHSCORE — BATTLE MONSTER ARENA", font=("Segoe UI", 18, "bold"), fg="#F59E0B", bg="#090D16").pack(pady=(22, 14))
        box = tk.Frame(self.container, bg="#111827", padx=24, pady=18, highlightbackground="#334155", highlightthickness=1)
        box.pack(fill="x", padx=40)

        skor_list = self.game.score_mgr.muat_highscore()
        if not skor_list:
            tk.Label(box, text="Belum ada data skor.", fg="#94A3B8", bg="#111827").pack()
        else:
            for idx, item in enumerate(skor_list, 1):
                teks = f"#{idx}   {item['nama']:<18} | Skor: {item['skor']:<5} | Stage {item['stage']} | {item['status']}"
                warna = "#4ADE80" if item["status"] == "MENANG" else "#F8FAFC"
                tk.Label(box, text=teks, font=("Consolas", 11, "bold"), fg=warna, bg="#111827", anchor="w").pack(fill="x", pady=4)

        self._btn(self.container, "← Kembali ke Menu Utama", self.tampilkan_menu_gui, "#475569", width=26).pack(pady=22)
