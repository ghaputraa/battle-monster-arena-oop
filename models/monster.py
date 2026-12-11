"""
Modul: models/monster.py
Penanggung Jawab: Muhamad Sendi Padillah (2021912025018)
Konsep OOP: Inheritance & Polymorphism (Boss Rage Mode Fase 2 & Burn/Critical Attack)
"""

import random
from .character import Character


class Monster(Character):
    """Child class yang merepresentasikan musuh/monster di arena."""

    def __init__(
        self,
        nama: str,
        hp: int,
        attack_power: int,
        tipe_monster: str = "Normal",
        poin_hadiah: int = 100,
        gold_hadiah: int = 50,
        is_boss: bool = False
    ):
        super().__init__(nama, hp, attack_power)
        self.tipe_monster = tipe_monster
        self.poin_hadiah = poin_hadiah
        self.gold_hadiah = gold_hadiah
        self.is_boss = is_boss
        self.rage_mode = False

    def cek_dan_aktifkan_rage(self) -> bool:
        """Mengaktifkan Boss Phase 2 (Rage Mode) saat HP Boss <= 50%."""
        if self.is_boss and not self.rage_mode and self.is_alive() and self.get_hp() <= (self.get_max_hp() * 0.5):
            self.rage_mode = True
            self.tingkatkan_attack(7)
            return True
        return False

    def serang(self, target: Character) -> dict:
        if self.stunned:
            self.stunned = False
            return {
                "aksi": "Terkena Stun",
                "damage": 0,
                "is_crit": False,
                "dodged": False,
                "pesan": f"💫 {self.nama} masih terkena STUN dan melewatkan gilirannya!"
            }

        variasi = random.randint(-2, 4)
        base_dmg = max(5, self._attack_power + variasi)
        peluang_crit = 0.35 if self.rage_mode else 0.22
        is_crit = random.random() < peluang_crit

        raw_damage = int(base_dmg * 1.7) if is_crit else base_dmg
        actual_damage = target.terima_damage(raw_damage)

        if actual_damage == 0:
            return {
                "aksi": "Meleset (Dodge)",
                "damage": 0,
                "is_crit": False,
                "dodged": True,
                "pesan": f"💨 {target.nama} bergerak secepat kilat dan MENGHINDARI serangan {self.nama}!"
            }

        efek_tambahan = ""
        if self.is_boss and (self.rage_mode or random.random() < 0.35):
            target.terapkan_burn(durasi=2, damage_per_turn=7)
            efek_tambahan = " + Efek BURN!"

        if is_crit:
            jenis = "CRITICAL HIT"
            pesan = f"💥 [CRITICAL!] {self.nama} menghantam {target.nama} sebesar {actual_damage} DMG{efek_tambahan}"
        else:
            jenis = "Serangan Liar"
            pesan = f"{self.nama} menyerang {target.nama} sebesar {actual_damage} DMG{efek_tambahan}"

        return {
            "aksi": jenis,
            "damage": actual_damage,
            "is_crit": is_crit,
            "dodged": False,
            "pesan": pesan
        }