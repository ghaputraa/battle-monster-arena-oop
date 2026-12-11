"""
Modul: ui/gui_tkinter.py
Penanggung Jawab: Itsna Najmiatun Nafisah (2021912025015) & Selviana Putri (2021912025032)
Konsep OOP: Visual 2D Canvas GUI dengan Multi-Class Hero, Smooth Tween Animation, Particle FX, Armory Shop, & Audio
"""

import random
from core.shop import ArmoryShop
from ui.sound_fx import SoundFX


class TkinterGameUI:
    """Antarmuka Grafis 2D Interaktif Lanjutan berbasis Tkinter Canvas."""

    def __init__(self, game_engine):
        import tkinter as tk
        from tkinter import messagebox

        self.tk = tk
        self.messagebox = messagebox
        self.game = game_engine
        self.sfx = SoundFX(aktif=True)

        self.root = tk.Tk()
        self.root.title("BATTLE MONSTER ARENA V2 — VISUAL 2D RPG (OOP PYTHON)")
        self.root.geometry("920x660")
        self.root.configure(bg="#070B14")

        self.container = tk.Frame(self.root, bg="#070B14")
        self.container.pack(fill="both", expand=True, padx=14, pady=12)

        self.sedang_animasi = False
        self.riwayat_log = []
        self.kelas_terpilih = "1"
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

    def tampilkan_menu_gui(self) -> None:
        self._clear()
        tk = self.tk

        banner = tk.Canvas(self.container, height=145, bg="#0F172A", highlightthickness=1, highlightbackground="#1E293B")
        banner.pack(fill="x", pady=(4, 12))
        w = 880
        banner.create_oval(740, 12, 805, 77, fill="#FEF08A", outline="")
        banner.create_polygon(0, 145, 160, 65, 320, 145, fill="#1E293B", outline="")
        banner.create_polygon(240, 145, 450, 50, 660, 145, fill="#162032", outline="")
        banner.create_polygon(560, 145, 740, 70, 920, 145, fill="#1E293B", outline="")
        banner.create_text(w // 2, 54, text="⚔️ BATTLE MONSTER ARENA V2 ⚔️", font=("Segoe UI", 23, "bold"), fill="#F59E0B")
        banner.create_text(w // 2, 92, text="Multi-Class RPG • Smooth 2D Animation • Armory Shop • Boss Rage Mode", font=("Segoe UI", 10, "bold"), fill="#38BDF8")

        card = tk.Frame(self.container, bg="#111827", padx=28, pady=18, highlightbackground="#334155", highlightthickness=1)
        card.pack(fill="x", padx=24, pady=4)

        top_row = tk.Frame(card, bg="#111827")
        top_row.pack(fill="x", pady=(0, 12))

        tk.Label(top_row, text="NAMA KARAKTER HERO:", font=("Segoe UI", 10, "bold"), fg="#38BDF8", bg="#111827").pack(side="left")
        entry_nama = tk.Entry(top_row, font=("Segoe UI", 11, "bold"), bg="#070B14", fg="#F8FAFC", insertbackground="white", relief="flat", width=26)
        entry_nama.insert(0, "Ksatria Vinus")
        entry_nama.pack(side="left", padx=12, ipady=5)

        var_sfx = tk.BooleanVar(value=self.sfx.aktif)
        tk.Checkbutton(
            top_row, text="🔊 Efek Suara", variable=var_sfx,
            command=lambda: setattr(self.sfx, "aktif", var_sfx.get()),
            bg="#111827", fg="#CBD5E1", selectcolor="#0F172A", activebackground="#111827", font=("Segoe UI", 9, "bold")
        ).pack(side="right")

        tk.Label(card, text="PILIH PERAN / KELAS HERO:", font=("Segoe UI", 10, "bold"), fg="#F59E0B", bg="#111827").pack(anchor="w", pady=(0, 8))

        kelas_frame = tk.Frame(card, bg="#111827")
        kelas_frame.pack(fill="x", pady=(0, 14))
        for i in range(3):
            kelas_frame.columnconfigure(i, weight=1)

        var_kelas = tk.StringVar(value=self.kelas_terpilih)
        opsi_kelas = [
            ("1", "🛡️ KSATRIA (Tank/Stun)", "HP: 140 | ATK: 22 | Mana: 60\nJurus: Shield Bash (65% Stun)", "#0284C7"),
            ("2", "🔮 PENYIHIR (Burst/Burn)", "HP: 105 | ATK: 26 | Mana: 100\nJurus: Meteor Burn (Bakar 2 Turn)", "#7C3AED"),
            ("3", "🗡️ ASSASSIN (Crit/Dodge)", "HP: 110 | ATK: 25 | Mana: 75\nPasif: 28% Dodge | Shadow Strike", "#059669"),
        ]
        for idx, (kode, judul, desk, warna) in enumerate(opsi_kelas):
            box = tk.Frame(kelas_frame, bg="#0B1120", padx=12, pady=10, highlightbackground=warna, highlightthickness=2)
            box.grid(row=0, column=idx, padx=6, sticky="nsew")
            tk.Radiobutton(
                box, text=judul, variable=var_kelas, value=kode,
                bg="#0B1120", fg=warna, selectcolor="#070B14", activebackground="#0B1120",
                font=("Segoe UI", 10, "bold"), cursor="hand2"
            ).pack(anchor="w")
            tk.Label(box, text=desk, bg="#0B1120", fg="#CBD5E1", font=("Segoe UI", 9), justify="left").pack(anchor="w", pady=(4, 0))

        action_row = tk.Frame(card, bg="#111827")
        action_row.pack(pady=4)

        self._btn(
            action_row, "▶  MULAI PERTARUNGAN",
            lambda: self.mulai_battle_gui(entry_nama.get(), var_kelas.get()),
            "#16A34A", width=26, pady=10
        ).grid(row=0, column=0, padx=8)

        self._btn(action_row, "🏆  TOP 5 HIGHSCORE", self.tampilkan_highscore_gui, "#0284C7", width=22, pady=10).grid(row=0, column=1, padx=8)
        self._btn(action_row, "✖  KELUAR", self.root.quit, "#DC2626", width=14, pady=10).grid(row=0, column=2, padx=8)

    def mulai_battle_gui(self, nama_hero: str, kode_kelas: str) -> None:
        self.kelas_terpilih = kode_kelas
        self.game.inisialisasi_sesi(nama_hero, kode_kelas)
        self.indeks_stage = 0
        self.ronde = 1
        self.sedang_animasi = False
        m = self.game.daftar_monster[0]
        self.riwayat_log = [
            f"⚔️ Stage 1 dimulai! {self.game.player.nama} [{self.game.player.kelas_hero}] melawan {m.nama}!"
        ]
        self.bangun_layar_arena()

    def bangun_layar_arena(self) -> None:
        self._clear()
        tk = self.tk

        hud = tk.Frame(self.container, bg="#111827", padx=12, pady=8, highlightbackground="#1E293B", highlightthickness=1)
        hud.pack(fill="x", pady=(0, 8))

        self.lbl_hud = tk.Label(hud, text="", font=("Segoe UI", 11, "bold"), fg="#F59E0B", bg="#111827")
        self.lbl_hud.pack(side="left")

        tk.Button(
            hud, text="🏠 Menu Utama", command=self.tampilkan_menu_gui,
            bg="#334155", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", padx=10, cursor="hand2"
        ).pack(side="right")

        self.canvas = tk.Canvas(self.container, height=305, bg="#0F172A", highlightthickness=2, highlightbackground="#334155")
        self.canvas.pack(fill="x", pady=(0, 8))

        log_frame = tk.Frame(self.container, bg="#111827", padx=10, pady=6)
        log_frame.pack(fill="both", expand=True, pady=(0, 8))

        self.log_box = tk.Text(log_frame, height=5, bg="#050811", fg="#E2E8F0", font=("Consolas", 10), relief="flat", padx=8, pady=6)
        self.log_box.pack(fill="both", expand=True)
        self.log_box.tag_configure("hero", foreground="#38BDF8")
        self.log_box.tag_configure("monster", foreground="#FCA5A5")
        self.log_box.tag_configure("system", foreground="#4ADE80", font=("Consolas", 10, "bold"))

        btn_bar = tk.Frame(self.container, bg="#111827", padx=8, pady=8)
        btn_bar.pack(fill="x")
        for i in range(4):
            btn_bar.columnconfigure(i, weight=1)

        self.btn_attack = self._btn(btn_bar, "⚔️ Serangan Dasar", lambda: self.eksekusi_giliran("1"), "#0284C7", width=18, pady=10)
        self.btn_attack.grid(row=0, column=0, padx=4, sticky="ew")

        self.btn_skill = self._btn(btn_bar, "🔥 Jurus Spesial", lambda: self.eksekusi_giliran("2"), "#7C3AED", width=18, pady=10)
        self.btn_skill.grid(row=0, column=1, padx=4, sticky="ew")

        self.btn_potion = self._btn(btn_bar, "🧪 Minum Potion", lambda: self.eksekusi_giliran("3"), "#16A34A", width=18, pady=10)
        self.btn_potion.grid(row=0, column=2, padx=4, sticky="ew")

        self.btn_guard = self._btn(btn_bar, "🛡️ Guard (+20 Mana)", lambda: self.eksekusi_giliran("4"), "#D97706", width=18, pady=10)
        self.btn_guard.grid(row=0, column=3, padx=4, sticky="ew")

        self.gambar_scene()
        self.perbarui_hud_dan_log()

    def _gambar_latar_arena(self, w: int, h: int, rage_boss: bool = False) -> None:
        c = self.canvas
        langit = "#1E0B16" if rage_boss else "#0B132B"
        bulan = "#F87171" if rage_boss else "#FEF08A"
        c.create_rectangle(0, 0, w, 220, fill=langit, outline="")
        c.create_oval(w - 135, 22, w - 75, 82, fill=bulan, outline="#FDE047", width=2)
        for sx, sy in [(80, 35), (190, 55), (310, 28), (440, 48), (560, 30), (650, 62)]:
            c.create_oval(sx, sy, sx + 3, sy + 3, fill="#E2E8F0", outline="")
        c.create_polygon(0, 220, 140, 115, 290, 220, fill="#1C2541", outline="")
        c.create_polygon(220, 220, 440, 95, 660, 220, fill="#16213E", outline="")
        c.create_polygon(540, 220, 730, 120, w, 220, fill="#1C2541", outline="")
        c.create_rectangle(0, 220, w, h, fill="#1E293B", outline="#475569", width=2)
        c.create_line(0, 252, w, 252, fill="#334155", dash=(6, 4))

    def _gambar_bar_kanvas(self, x: int, y: int, lebar: int, nilai: int, maks: int, warna_utama: str, label: str) -> None:
        c = self.canvas
        rasio = max(0.0, min(1.0, nilai / maks)) if maks > 0 else 0
        c.create_rectangle(x, y, x + lebar, y + 16, fill="#070B14", outline="#64748B", width=1)
        if rasio > 0:
            c.create_rectangle(x + 1, y + 1, x + int((lebar - 1) * rasio), y + 15, fill=warna_utama, outline="")
        c.create_text(x + lebar // 2, y + 8, text=f"{label}: {nilai}/{maks}", fill="white", font=("Segoe UI", 8, "bold"))

    def _gambar_hero_sprite(self, cx: int, cy: int, player) -> None:
        c = self.canvas
        c.create_oval(cx - 35, cy + 52, cx + 35, cy + 66, fill="#070B14", outline="")
        kelas = player.kelas_hero

        if kelas == "Penyihir":
            c.create_polygon(cx - 22, cy - 12, cx - 32, cy + 56, cx + 32, cy + 56, cx + 22, cy - 12, fill="#6D28D9", outline="#C084FC", width=2)
            c.create_oval(cx - 15, cy - 44, cx + 15, cy - 14, fill="#FDE68A", outline="#F59E0B", width=2)
            c.create_polygon(cx - 24, cy - 38, cx, cy - 72, cx + 24, cy - 38, fill="#4C1D95", outline="#A855F7", width=2)
            c.create_line(cx + 22, cy + 54, cx + 34, cy - 36, fill="#92400E", width=5)
            c.create_oval(cx + 26, cy - 48, cx + 44, cy - 30, fill="#38BDF8", outline="#E0F2FE", width=2)
        elif kelas == "Assassin":
            c.create_polygon(cx - 16, cy - 26, cx - 44, cy - 8, cx - 12, cy - 12, fill="#EF4444", outline="")
            c.create_rectangle(cx - 15, cy + 24, cx - 4, cy + 56, fill="#1E293B", outline="#0F172A")
            c.create_rectangle(cx + 4, cy + 24, cx + 15, cy + 56, fill="#1E293B", outline="#0F172A")
            c.create_rectangle(cx - 18, cy - 15, cx + 18, cy + 26, fill="#065F46", outline="#34D399", width=2)
            c.create_oval(cx - 15, cy - 45, cx + 15, cy - 15, fill="#1E293B", outline="#10B981", width=2)
            c.create_rectangle(cx - 4, cy - 34, cx + 13, cy - 28, fill="#34D399", outline="")
            c.create_polygon(cx + 18, cy + 8, cx + 48, cy - 10, cx + 22, cy + 16, fill="#E2E8F0", outline="#34D399")
        else:
            c.create_polygon(cx - 18, cy - 10, cx - 38, cy + 52, cx - 5, cy + 48, fill="#DC2626", outline="")
            c.create_rectangle(cx - 16, cy + 25, cx - 4, cy + 56, fill="#475569", outline="#1E293B")
            c.create_rectangle(cx + 4, cy + 25, cx + 16, cy + 56, fill="#475569", outline="#1E293B")
            c.create_rectangle(cx - 20, cy - 15, cx + 20, cy + 28, fill="#0284C7", outline="#38BDF8", width=2)
            c.create_oval(cx - 32, cy - 8, cx - 10, cy + 24, fill="#1E3A8A", outline="#F59E0B", width=2)
            c.create_oval(cx - 16, cy - 46, cx + 16, cy - 14, fill="#94A3B8", outline="#E2E8F0", width=2)
            c.create_rectangle(cx - 6, cy - 33, cx + 14, cy - 27, fill="#0F172A", outline="")
            c.create_polygon(cx - 6, cy - 46, cx, cy - 62, cx + 8, cy - 46, fill="#F59E0B", outline="")
            c.create_line(cx + 22, cy + 12, cx + 56, cy - 34, fill="#38BDF8", width=5)
            c.create_line(cx + 22, cy + 12, cx + 56, cy - 34, fill="#FFFFFF", width=2)

        if player.sedang_bertahan:
            c.create_oval(cx - 44, cy - 58, cx + 44, cy + 62, outline="#F59E0B", width=3, dash=(5, 3))

    def _gambar_monster_sprite(self, cx: int, cy: int, monster) -> None:
        c = self.canvas
        c.create_oval(cx - 45, cy + 52, cx + 45, cy + 68, fill="#070B14", outline="")
        nama_monster = monster.nama

        if "Goblin" in nama_monster:
            c.create_oval(cx - 26, cy - 12, cx + 26, cy + 48, fill="#15803D", outline="#4ADE80", width=2)
            c.create_oval(cx - 22, cy - 46, cx + 22, cy - 6, fill="#16A34A", outline="#4ADE80", width=2)
            c.create_polygon(cx - 20, cy - 32, cx - 44, cy - 42, cx - 22, cy - 20, fill="#16A34A", outline="")
            c.create_polygon(cx + 20, cy - 32, cx + 44, cy - 42, cx + 22, cy - 20, fill="#16A34A", outline="")
            c.create_oval(cx - 12, cy - 32, cx - 4, cy - 24, fill="#EF4444", outline="")
            c.create_oval(cx + 4, cy - 32, cx + 12, cy - 24, fill="#EF4444", outline="")
            c.create_line(cx - 24, cy + 14, cx - 54, cy - 22, fill="#92400E", width=8)
        elif "Orc" in nama_monster:
            c.create_rectangle(cx - 34, cy - 18, cx + 34, cy + 52, fill="#4C1D95", outline="#A855F7", width=2)
            c.create_oval(cx - 24, cy - 52, cx + 24, cy - 12, fill="#581C87", outline="#C084FC", width=2)
            c.create_polygon(cx - 14, cy - 18, cx - 10, cy - 28, cx - 6, cy - 18, fill="white", outline="")
            c.create_polygon(cx + 6, cy - 18, cx + 10, cy - 28, cx + 14, cy - 18, fill="white", outline="")
            c.create_oval(cx - 13, cy - 38, cx - 5, cy - 30, fill="#FACC15", outline="")
            c.create_oval(cx + 5, cy - 38, cx + 13, cy - 30, fill="#FACC15", outline="")
            c.create_line(cx - 32, cy + 22, cx - 62, cy - 32, fill="#CBD5E1", width=6)
            c.create_polygon(cx - 62, cy - 32, cx - 82, cy - 16, cx - 52, cy - 8, fill="#94A3B8", outline="white")
        else:
            if monster.rage_mode:
                c.create_oval(cx - 68, cy - 72, cx + 68, cy + 68, outline="#EF4444", width=3, dash=(6, 3))
            c.create_polygon(cx, cy - 10, cx + 78, cy - 68, cx + 56, cy + 18, fill="#991B1B", outline="#F87171", width=2)
            c.create_polygon(cx - 10, cy - 10, cx - 65, cy - 60, cx - 45, cy + 10, fill="#7F1D1D", outline="#F87171", width=2)
            c.create_oval(cx - 36, cy - 16, cx + 38, cy + 54, fill="#DC2626", outline="#F59E0B", width=2)
            c.create_oval(cx - 28, cy - 56, cx + 24, cy - 12, fill="#B91C1C", outline="#F59E0B", width=2)
            c.create_polygon(cx - 12, cy - 52, cx - 22, cy - 78, cx - 2, cy - 54, fill="#F59E0B", outline="")
            c.create_polygon(cx + 6, cy - 52, cx + 18, cy - 78, cx + 16, cy - 54, fill="#F59E0B", outline="")
            c.create_oval(cx - 16, cy - 40, cx - 6, cy - 30, fill="#FEF08A", outline="")

        if monster.stunned:
            c.create_text(cx, cy - 72, text="💫 STUNNED", fill="#FACC15", font=("Segoe UI", 10, "bold"))
        elif monster.burn_turns > 0:
            c.create_text(cx, cy - 72, text=f"🔥 BURN ({monster.burn_turns})", fill="#FB923C", font=("Segoe UI", 10, "bold"))

    def gambar_scene(self, hero_offset: int = 0, monster_offset: int = 0, efek_proyektil=None, teks_melayang=None, partikel: bool = False) -> None:
        self.canvas.update_idletasks()
        w = max(880, self.canvas.winfo_width())
        h = 305
        self.canvas.delete("all")

        p = self.game.player
        m = self.game.daftar_monster[self.indeks_stage]
        self._gambar_latar_arena(w, h, rage_boss=m.rage_mode)

        hero_x = 195 + hero_offset
        monster_x = (w - 205) + monster_offset
        base_y = 180

        self._gambar_hero_sprite(hero_x, base_y, p)
        self._gambar_monster_sprite(monster_x, base_y, m)

        self.canvas.create_text(195, 22, text=f"🦸 {p.nama} [{p.kelas_hero}]", fill="#38BDF8", font=("Segoe UI", 11, "bold"))
        hp_warna = "#22C55E" if p.get_hp() > p.get_max_hp() * 0.35 else "#EF4444"
        self._gambar_bar_kanvas(100, 36, 190, p.get_hp(), p.get_max_hp(), hp_warna, "HP")
        self._gambar_bar_kanvas(100, 56, 190, p.mana, p.max_mana, "#3B82F6", "MANA")
        if p.burn_turns > 0:
            self.canvas.create_text(195, 82, text=f"🔥 BURN ({p.burn_turns} turn)", fill="#FB923C", font=("Segoe UI", 9, "bold"))

        rage_lbl = " [RAGE!]" if m.rage_mode else ""
        self.canvas.create_text(w - 205, 22, text=f"👹 {m.nama}{rage_lbl}", fill="#F87171", font=("Segoe UI", 11, "bold"))
        self._gambar_bar_kanvas(w - 300, 36, 190, m.get_hp(), m.get_max_hp(), "#EF4444", "HP MUSUH")

        if efek_proyektil:
            px, py, warna_efek, radius = efek_proyektil
            self.canvas.create_oval(px - radius, py - radius, px + radius, py + radius, fill=warna_efek, outline="white", width=2)
            if partikel:
                for _ in range(10):
                    dx = random.randint(-45, 45)
                    dy = random.randint(-45, 45)
                    self.canvas.create_oval(px + dx - 4, py + dy - 4, px + dx + 4, py + dy + 4, fill="#FDE047", outline="")

        if teks_melayang:
            tx, ty, teks_str, warna_teks = teks_melayang
            self.canvas.create_text(tx, ty, text=teks_str, fill=warna_teks, font=("Segoe UI", 16, "bold"))

    def perbarui_hud_dan_log(self) -> None:
        p = self.game.player
        s = self.game.score_mgr
        total_pot = p.potion_count + p.super_potion_count
        self.lbl_hud.config(
            text=f"STAGE {s.level}/3  |  RONDE {self.ronde}  |  SKOR: {s.get_skor()}  |  💰 GOLD: {p.gold}  |  ATK: {p.get_attack_power()}"
        )
        self.btn_skill.config(
            text=f"🔥 {p.nama_jurus} ({p.biaya_jurus} Mana)",
            state="normal" if p.mana >= p.biaya_jurus else "disabled"
        )
        self.btn_potion.config(text=f"🧪 Potion ({total_pot}x)")

        self.log_box.config(state="normal")
        self.log_box.delete("1.0", "end")
        for baris in self.riwayat_log[-6:]:
            tag = "system" if baris.startswith(">>") or baris.startswith("⚔️") or "RAGE" in baris else (
                "monster" if "menyerang" in baris or "CRITICAL" in baris or "BURN" in baris else "hero"
            )
            self.log_box.insert("end", baris + "\n", tag)
        self.log_box.see("end")
        self.log_box.config(state="disabled")

    def _set_tombol_aktif(self, aktif: bool) -> None:
        st = "normal" if aktif else "disabled"
        self.btn_attack.config(state=st)
        self.btn_potion.config(state=st)
        self.btn_guard.config(state=st)
        if aktif and self.game.player.mana >= self.game.player.biaya_jurus:
            self.btn_skill.config(state="normal")
        else:
            self.btn_skill.config(state="disabled")

    def _animasi_maju(self, langkah: list, idx: int, arah_hero: bool, efek, teks, selesai_cb) -> None:
        if idx >= len(langkah):
            selesai_cb()
            return
        off = langkah[idx]
        if arah_hero:
            self.gambar_scene(
                hero_offset=off,
                monster_offset=(14 if idx == len(langkah) // 2 else 0),
                efek_proyektil=(efek if idx == len(langkah) // 2 else None),
                teks_melayang=(teks if idx >= len(langkah) // 2 else None),
                partikel=(idx == len(langkah) // 2)
            )
        else:
            self.gambar_scene(
                hero_offset=(-14 if idx == len(langkah) // 2 else 0),
                monster_offset=-off,
                efek_proyektil=(efek if idx == len(langkah) // 2 else None),
                teks_melayang=(teks if idx >= len(langkah) // 2 else None),
                partikel=(idx == len(langkah) // 2)
            )
        self.root.after(75, lambda: self._animasi_maju(langkah, idx + 1, arah_hero, efek, teks, selesai_cb))

    def eksekusi_giliran(self, kode: str) -> None:
        if self.sedang_animasi:
            return

        p = self.game.player
        m = self.game.daftar_monster[self.indeks_stage]

        for msg_status in p.proses_status_awal_giliran():
            self.riwayat_log.append(msg_status)
        if not p.is_alive():
            self.perbarui_hud_dan_log()
            self._selesai_ronde()
            return

        if kode == "1":
            res = p.serang(m)
            self.sfx.mainkan("attack")
        elif kode == "2":
            res = p.jurus_spesial(m)
            if not res["berhasil"]:
                self.messagebox.showwarning("Mana Kurang", res["pesan"])
                return
            self.sfx.mainkan("skill")
        elif kode == "3":
            res = p.gunakan_potion()
            if not res["berhasil"]:
                self.messagebox.showwarning("Potion Habis", res["pesan"])
                return
            self.sfx.mainkan("heal")
        else:
            res = p.bertahan_dan_fokus()
            self.sfx.mainkan("guard")

        self.sedang_animasi = True
        self._set_tombol_aktif(False)
        self.riwayat_log.append(f"[Ronde {self.ronde}] {res['pesan']}")
        self.perbarui_hud_dan_log()

        w = max(880, self.canvas.winfo_width())
        if kode in ("1", "2"):
            warna = "#38BDF8" if kode == "1" else "#A855F7"
            rad = 24 if kode == "1" else 42
            label_dmg = f"-{res.get('damage', 0)} DMG" if kode == "1" else f"-{res.get('damage', 0)} {p.nama_jurus.upper()}!"
            self._animasi_maju(
                [35, 85, 130, 70, 0], 0, True,
                (w - 225, 165, warna, rad),
                (w - 205, 95, label_dmg, warna),
                lambda: self._lanjut_setelah_aksi_pemain(m)
            )
        elif kode == "3":
            self.gambar_scene(efek_proyektil=(195, 165, "#22C55E", 34), teks_melayang=(195, 95, f"+{res.get('heal', 45)} HP", "#4ADE80"))
            self.root.after(550, lambda: self._lanjut_setelah_aksi_pemain(m))
        else:
            self.gambar_scene(teks_melayang=(195, 95, "🛡️ GUARD +20 MANA", "#F59E0B"))
            self.root.after(550, lambda: self._lanjut_setelah_aksi_pemain(m))

    def _lanjut_setelah_aksi_pemain(self, m) -> None:
        p = self.game.player
        self.gambar_scene()

        if not m.is_alive():
            self._tangani_kemenangan_monster(m)
            return

        if m.cek_dan_aktifkan_rage():
            self.sfx.mainkan("hit")
            self.riwayat_log.append(f"🔥⚠️ BOSS RAGE MODE! {m.nama} mengamuk! Serangan meningkat drastis!")

        for msg_m in m.proses_status_awal_giliran():
            self.riwayat_log.append(msg_m)
        if not m.is_alive():
            self.perbarui_hud_dan_log()
            self._tangani_kemenangan_monster(m)
            return

        res_m = m.serang(p)
        self.riwayat_log.append(f"[Ronde {self.ronde}] {res_m['pesan']}")
        self.perbarui_hud_dan_log()

        if res_m.get("aksi") == "Terkena Stun":
            self.gambar_scene(teks_melayang=(self.canvas.winfo_width() - 205, 95, "💫 STUNNED!", "#FACC15"))
            self.root.after(550, self._selesai_ronde)
            return

        if res_m.get("dodged"):
            self.gambar_scene(hero_offset=-28, teks_melayang=(195, 95, "💨 DODGE!", "#34D399"))
            self.root.after(550, self._selesai_ronde)
            return

        self.sfx.mainkan("hit")
        warna_serang = "#EF4444" if res_m.get("is_crit") else "#F97316"
        label_dmg = f"-{res_m.get('damage', 0)} CRIT!" if res_m.get("is_crit") else f"-{res_m.get('damage', 0)} DMG"
        self._animasi_maju(
            [35, 85, 130, 70, 0], 0, False,
            (215, 165, warna_serang, 28),
            (195, 95, label_dmg, warna_serang),
            self._selesai_ronde
        )

    def _tangani_kemenangan_monster(self, m) -> None:
        p = self.game.player
        self.game.score_mgr.tambah_skor(m.poin_hadiah)
        p.gold += m.gold_hadiah
        self.riwayat_log.append(f">> {m.nama} dikalahkan! (+{m.poin_hadiah} Poin & +{m.gold_hadiah} Gold)")

        if self.indeks_stage < len(self.game.daftar_monster) - 1:
            self.sfx.mainkan("shop")
            self.game.score_mgr.naik_level()
            pulih = p.pulihkan_hp(25)
            self.indeks_stage += 1
            self.ronde = 1
            self.sedang_animasi = False
            self.tampilkan_armory_shop_gui(pulih, m.gold_hadiah)
        else:
            self.sfx.mainkan("win")
            self.game.score_mgr.monster_dikalahkan += 1
            self.game.score_mgr.simpan_highscore(p.nama, "MENANG", p.kelas_hero)
            self.perbarui_hud_dan_log()
            self.messagebox.showinfo(
                "🏆 JUARA ARENA!",
                f"Selamat {p.nama} [{p.kelas_hero}]! Seluruh gelombang monster dikalahkan!\nSkor Akhir: {self.game.score_mgr.get_skor()} Poin"
            )
            self.tampilkan_menu_gui()

    def _selesai_ronde(self) -> None:
        p = self.game.player
        self.gambar_scene()

        if not p.is_alive():
            self.sfx.mainkan("lose")
            self.game.score_mgr.simpan_highscore(p.nama, "GAME OVER", p.kelas_hero)
            self.messagebox.showerror(
                "💀 GAME OVER",
                f"{p.nama} [{p.kelas_hero}] telah gugur di arena!\nSkor Akhir: {self.game.score_mgr.get_skor()} Poin"
            )
            self.tampilkan_menu_gui()
            return

        self.ronde += 1
        self.sedang_animasi = False
        self.perbarui_hud_dan_log()
        self._set_tombol_aktif(True)

    def tampilkan_armory_shop_gui(self, pulih_hp: int, bonus_gold: int) -> None:
        self._clear()
        tk = self.tk
        p = self.game.player

        tk.Label(self.container, text="⚒️ ARMORY SHOP — UPGRADE ANTAR-STAGE", font=("Segoe UI", 18, "bold"), fg="#F59E0B", bg="#070B14").pack(pady=(14, 4))
        tk.Label(
            self.container,
            text=f"Stage Clear! (+{pulih_hp} HP & +{bonus_gold} Gold) — Siapkan dirimu menghadapi {self.game.daftar_monster[self.indeks_stage].nama}!",
            font=("Segoe UI", 10), fg="#4ADE80", bg="#070B14"
        ).pack(pady=(0, 12))

        lbl_stat = tk.Label(self.container, text="", font=("Segoe UI", 11, "bold"), fg="#38BDF8", bg="#111827", padx=18, pady=8)
        lbl_stat.pack(pady=(0, 12))

        def refresh_stat():
            lbl_stat.config(
                text=f"💰 Gold: {p.gold} G   |   ❤️ HP: {p.get_hp()}/{p.get_max_hp()}   |   ⚔️ ATK: {p.get_attack_power()}   |   🔵 Max Mana: {p.max_mana}   |   ✨ Super Potion: {p.super_potion_count}x"
            )

        refresh_stat()

        grid = tk.Frame(self.container, bg="#070B14")
        grid.pack(fill="x", padx=40)
        for i in range(2):
            grid.columnconfigure(i, weight=1)

        def beli(kode_item):
            res = ArmoryShop.beli_item(p, kode_item)
            if res["berhasil"]:
                self.sfx.mainkan("shop")
                refresh_stat()
            else:
                self.messagebox.showwarning("Gold Tidak Cukup", res["pesan"])

        for idx, item in enumerate(ArmoryShop.KATALOG):
            card = tk.Frame(grid, bg="#111827", padx=16, pady=12, highlightbackground="#334155", highlightthickness=1)
            card.grid(row=idx // 2, column=idx % 2, padx=8, pady=8, sticky="nsew")
            tk.Label(card, text=item["nama"], font=("Segoe UI", 11, "bold"), fg="#F8FAFC", bg="#111827").pack(anchor="w")
            tk.Label(card, text=item["deskripsi"], font=("Segoe UI", 9), fg="#94A3B8", bg="#111827", wraplength=340, justify="left").pack(anchor="w", pady=(4, 8))
            self._btn(card, f"Beli ({item['harga']} Gold)", lambda k=item["kode"]: beli(k), "#0284C7", width=18, pady=6).pack(anchor="e")

        def lanjut_stage():
            next_m = self.game.daftar_monster[self.indeks_stage]
            self.riwayat_log.append(f">> Memasuki Stage {self.game.score_mgr.level}! Lawan berikutnya: {next_m.nama}!")
            self.bangun_layar_arena()

        self._btn(self.container, "▶  LANJUT KE STAGE BERIKUTNYA", lanjut_stage, "#16A34A", width=32, pady=10).pack(pady=18)

    def tampilkan_highscore_gui(self) -> None:
        self._clear()
        tk = self.tk
        tk.Label(self.container, text="🏆 TOP 5 HIGHSCORE — BATTLE MONSTER ARENA V2", font=("Segoe UI", 18, "bold"), fg="#F59E0B", bg="#070B14").pack(pady=(22, 14))
        box = tk.Frame(self.container, bg="#111827", padx=24, pady=18, highlightbackground="#334155", highlightthickness=1)
        box.pack(fill="x", padx=36)

        skor_list = self.game.score_mgr.muat_highscore()
        if not skor_list:
            tk.Label(box, text="Belum ada data skor.", fg="#94A3B8", bg="#111827").pack()
        else:
            for idx, item in enumerate(skor_list, 1):
                kelas = item.get("kelas", "Ksatria")
                teks = f"#{idx}  {item['nama']:<16} [{kelas:<8}] | Skor: {item['skor']:<5} | Stage {item['stage']} | {item['status']}"
                warna = "#4ADE80" if item["status"] == "MENANG" else "#F8FAFC"
                tk.Label(box, text=teks, font=("Consolas", 11, "bold"), fg=warna, bg="#111827", anchor="w").pack(fill="x", pady=4)

        self._btn(self.container, "← Kembali ke Menu Utama", self.tampilkan_menu_gui, "#475569", width=26).pack(pady=22)