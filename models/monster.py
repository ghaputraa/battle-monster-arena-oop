"""
Modul: models/monster.py
Penanggung Jawab: Muhamad Sendi Padillah (2021912025018)
Konsep OOP: Inheritance (mewarisi Character) & Polymorphism (Method Overriding serangan acak & critical)
"""

import random
from .character import Character


class Monster(Character):
    """Child class yang merepresentasikan musuh/monster di arena."""

    def __init__(self, nama: str, hp: int, attack_power: int, tipe_monster: str = "Normal", poin_hadiah: int = 100):
        super().__init__(nama, hp, attack_power)
        self.tipe_monster = tipe_monster
        self.poin_hadiah = poin_hadiah

    def serang(self, target: Character) -> dict:
        """Polymorphism: Serangan monster dengan peluang 25% Critical Hit (1.75x damage)."""
        variasi = random.randint(-2, 4)
        base_dmg = max(5, self._attack_power + variasi)
        is_crit = random.random() < 0.25

        if is_crit:
            total_damage = int(base_dmg * 1.75)
            jenis = "CRITICAL HIT"
            pesan = f"[CRITICAL!] {self.nama} menghantam {target.nama} sebesar {total_damage} DMG!"
        else:
            total_damage = base_dmg
            jenis = "Serangan Liar"
            pesan = f"{self.nama} menyerang {target.nama} sebesar {total_damage} DMG."

        target.terima_damage(total_damage)
        return {
            "aksi": jenis,
            "damage": total_damage,
            "is_crit": is_crit,
            "pesan": pesan
        }
