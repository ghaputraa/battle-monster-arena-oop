"""
Modul: models/player.py
Penanggung Jawab: Bintang Amelia Putri (2021912025005)
Konsep OOP: Inheritance (mewarisi Character) & Polymorphism (Method Overriding)
"""

import random
from .character import Character


class Player(Character):
    """Child class yang merepresentasikan karakter pemain."""

    def __init__(self, nama: str, hp: int = 120, attack_power: int = 22):
        super().__init__(nama, hp, attack_power)
        self.mana = 60
        self.max_mana = 60
        self.potion_count = 3

    def serang(self, target: Character) -> dict:
        """
        Polymorphism (Method Overriding):
        Serangan pedang standar dengan variasi damage acak (+0 s.d. +6)
        serta memulihkan +10 Mana setiap kali menyerang.
        """
        bonus = random.randint(0, 6)
        total_damage = self._attack_power + bonus
        target.terima_damage(total_damage)
        self.mana = min(self.max_mana, self.mana + 10)
        return {
            "aksi": "Serangan Pedang",
            "damage": total_damage,
            "berhasil": True,
            "pesan": f"{self.nama} menebas {target.nama} sebesar {total_damage} DMG! (+10 Mana)"
        }

    def jurus_spesial(self, target: Character) -> dict:
        """Menyerang dengan kekuatan ganda (1.8x) menggunakan 30 Mana."""
        biaya_mana = 30
        if self.mana < biaya_mana:
            return {
                "aksi": "Jurus Spesial",
                "damage": 0,
                "berhasil": False,
                "pesan": f"Mana tidak cukup! Butuh {biaya_mana} Mana (saat ini: {self.mana})."
            }

        self.mana -= biaya_mana
        total_damage = int(self._attack_power * 1.8) + random.randint(2, 8)
        target.terima_damage(total_damage)
        return {
            "aksi": "Jurus Spesial (Slash Nova)",
            "damage": total_damage,
            "berhasil": True,
            "pesan": f"{self.nama} melepaskan SLASH NOVA ke {target.nama} sebesar {total_damage} DMG!"
        }

    def gunakan_potion(self) -> dict:
        """Menggunakan Health Potion untuk memulihkan 40 HP."""
        if self.potion_count <= 0:
            return {
                "aksi": "Gunakan Potion",
                "heal": 0,
                "berhasil": False,
                "pesan": "Health Potion sudah habis!"
            }

        self.potion_count -= 1
        pulih = self.pulihkan_hp(40)
        return {
            "aksi": "Gunakan Potion",
            "heal": pulih,
            "berhasil": True,
            "pesan": f"{self.nama} meminum Health Potion dan memulihkan +{pulih} HP! (Sisa Potion: {self.potion_count})"
        }
