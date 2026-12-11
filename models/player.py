"""
Modul: models/player.py
Penanggung Jawab: Bintang Amelia Putri (2021912025005)
Konsep OOP: Multi-Level Inheritance & Polymorphism (Knight, Mage, Assassin mewarisi Player -> Character)
"""

import random
from .character import Character


class Player(Character):
    """Base Child class untuk seluruh tipe Hero pemain."""

    def __init__(self, nama: str, hp: int = 120, attack_power: int = 22, max_mana: int = 60, kelas_hero: str = "Ksatria"):
        super().__init__(nama, hp, attack_power)
        self.kelas_hero = kelas_hero
        self.mana = max_mana
        self.max_mana = max_mana
        self.potion_count = 3
        self.super_potion_count = 0
        self.gold = 60
        self.nama_jurus = "Slash Nova"
        self.biaya_jurus = 30
        self.peluang_dodge = 0.05

    def terima_damage(self, damage: int, abaikan_guard: bool = False) -> int:
        if not abaikan_guard and damage > 0 and random.random() < self.peluang_dodge:
            return 0
        return super().terima_damage(damage, abaikan_guard=abaikan_guard)

    def bertahan_dan_fokus(self) -> dict:
        self.sedang_bertahan = True
        mana_sebelum = self.mana
        self.mana = min(self.max_mana, self.mana + 20)
        pulih_mana = self.mana - mana_sebelum
        return {
            "aksi": "Guard & Fokus",
            "berhasil": True,
            "damage": 0,
            "pesan": f"🛡️ {self.nama} memasang kuda-kuda bertahan (-60% DMG diterima) & memulihkan +{pulih_mana} Mana!"
        }

    def serang(self, target: Character) -> dict:
        self.sedang_bertahan = False
        bonus = random.randint(0, 6)
        raw_damage = self._attack_power + bonus
        actual_damage = target.terima_damage(raw_damage)
        self.mana = min(self.max_mana, self.mana + 12)
        return {
            "aksi": "Serangan Dasar",
            "damage": actual_damage,
            "berhasil": True,
            "pesan": f"{self.nama} menyerang {target.nama} sebesar {actual_damage} DMG! (+12 Mana)"
        }

    def jurus_spesial(self, target: Character) -> dict:
        self.sedang_bertahan = False
        if self.mana < self.biaya_jurus:
            return {
                "aksi": self.nama_jurus,
                "damage": 0,
                "berhasil": False,
                "pesan": f"Mana tidak cukup! Butuh {self.biaya_jurus} Mana (saat ini: {self.mana})."
            }
        self.mana -= self.biaya_jurus
        raw_damage = int(self._attack_power * 1.8) + random.randint(4, 9)
        actual_damage = target.terima_damage(raw_damage)
        return {
            "aksi": self.nama_jurus,
            "damage": actual_damage,
            "berhasil": True,
            "pesan": f"{self.nama} melepaskan {self.nama_jurus.upper()} ke {target.nama} sebesar {actual_damage} DMG!"
        }

    def gunakan_potion(self) -> dict:
        self.sedang_bertahan = False
        if self.super_potion_count > 0:
            self.super_potion_count -= 1
            pulih = self.pulihkan_hp(80)
            return {
                "aksi": "Super Potion",
                "berhasil": True,
                "heal": pulih,
                "pesan": f"✨ {self.nama} meminum SUPER POTION (+{pulih} HP)! Sisa Super Potion: {self.super_potion_count}."
            }
        if self.potion_count <= 0:
            return {
                "aksi": "Minum Potion",
                "berhasil": False,
                "heal": 0,
                "pesan": "Stok Potion sudah habis!"
            }
        self.potion_count -= 1
        pulih = self.pulihkan_hp(45)
        return {
            "aksi": "Minum Potion",
            "berhasil": True,
            "heal": pulih,
            "pesan": f"🧪 {self.nama} meminum Potion (+{pulih} HP). Sisa Potion: {self.potion_count}."
        }


class Knight(Player):
    """Kelas Ksatria: HP tebal (140), pertahanan kokoh, jurus Shield Bash dengan peluang Stun."""

    def __init__(self, nama: str):
        super().__init__(nama, hp=140, attack_power=22, max_mana=60, kelas_hero="Ksatria")
        self.nama_jurus = "Shield Bash"
        self.biaya_jurus = 25
        self.peluang_dodge = 0.05

    def jurus_spesial(self, target: Character) -> dict:
        self.sedang_bertahan = False
        if self.mana < self.biaya_jurus:
            return {"aksi": self.nama_jurus, "damage": 0, "berhasil": False, "pesan": f"Mana kurang! Butuh {self.biaya_jurus} Mana."}
        self.mana -= self.biaya_jurus
        actual_damage = target.terima_damage(int(self._attack_power * 1.65) + random.randint(3, 7))
        kena_stun = random.random() < 0.65
        if kena_stun:
            target.stunned = True
        teks_stun = " & membuat musuh STUN (lewat 1 giliran)!" if kena_stun else "!"
        return {
            "aksi": self.nama_jurus,
            "damage": actual_damage,
            "berhasil": True,
            "efek": "stun" if kena_stun else None,
            "pesan": f"🛡️ {self.nama} menghantamkan SHIELD BASH ({actual_damage} DMG){teks_stun}"
        }


class Mage(Player):
    """Kelas Penyihir: Mana besar (100), serangan sihir tinggi, jurus Meteor Burn (bakar 2 giliran)."""

    def __init__(self, nama: str):
        super().__init__(nama, hp=105, attack_power=26, max_mana=100, kelas_hero="Penyihir")
        self.nama_jurus = "Meteor Burn"
        self.biaya_jurus = 35
        self.peluang_dodge = 0.08

    def serang(self, target: Character) -> dict:
        self.sedang_bertahan = False
        actual_damage = target.terima_damage(self._attack_power + random.randint(2, 8))
        self.mana = min(self.max_mana, self.mana + 18)
        return {
            "aksi": "Arcane Bolt",
            "damage": actual_damage,
            "berhasil": True,
            "pesan": f"🔮 {self.nama} menembakkan Arcane Bolt ke {target.nama} ({actual_damage} DMG, +18 Mana)!"
        }

    def jurus_spesial(self, target: Character) -> dict:
        self.sedang_bertahan = False
        if self.mana < self.biaya_jurus:
            return {"aksi": self.nama_jurus, "damage": 0, "berhasil": False, "pesan": f"Mana kurang! Butuh {self.biaya_jurus} Mana."}
        self.mana -= self.biaya_jurus
        actual_damage = target.terima_damage(int(self._attack_power * 1.95) + random.randint(4, 10))
        target.terapkan_burn(durasi=2, damage_per_turn=10)
        return {
            "aksi": self.nama_jurus,
            "damage": actual_damage,
            "berhasil": True,
            "efek": "burn",
            "pesan": f"☄️ {self.nama} memanggil METEOR BURN ({actual_damage} DMG + Efek BURN 2 giliran)!"
        }


class Assassin(Player):
    """Kelas Assassin: Peluang Dodge 28% & Critical Hit tinggi pada Shadow Strike."""

    def __init__(self, nama: str):
        super().__init__(nama, hp=110, attack_power=25, max_mana=75, kelas_hero="Assassin")
        self.nama_jurus = "Shadow Strike"
        self.biaya_jurus = 30
        self.peluang_dodge = 0.28

    def serang(self, target: Character) -> dict:
        self.sedang_bertahan = False
        is_crit = random.random() < 0.30
        raw = int(self._attack_power * (1.6 if is_crit else 1.0)) + random.randint(1, 6)
        actual_damage = target.terima_damage(raw)
        self.mana = min(self.max_mana, self.mana + 15)
        label = "CRITICAL SLASH" if is_crit else "Serangan Cepat"
        return {
            "aksi": label,
            "damage": actual_damage,
            "berhasil": True,
            "pesan": f"🗡️ {self.nama} melakukan {label} ({actual_damage} DMG, +15 Mana)!"
        }

    def jurus_spesial(self, target: Character) -> dict:
        self.sedang_bertahan = False
        if self.mana < self.biaya_jurus:
            return {"aksi": self.nama_jurus, "damage": 0, "berhasil": False, "pesan": f"Mana kurang! Butuh {self.biaya_jurus} Mana."}
        self.mana -= self.biaya_jurus
        actual_damage = target.terima_damage(int(self._attack_power * 2.25) + random.randint(5, 12))
        return {
            "aksi": self.nama_jurus,
            "damage": actual_damage,
            "berhasil": True,
            "efek": "crit",
            "pesan": f"⚡ {self.nama} mengeksekusi SHADOW STRIKE mematikan sebesar {actual_damage} DMG!"
        }


def buat_hero_berdasarkan_kelas(nama: str, kode_kelas: str) -> Player:
    nama_bersih = nama.strip() if nama and nama.strip() else "Ksatria Vinus"
    kode = str(kode_kelas).strip().lower()
    if kode in ("2", "penyihir", "mage"):
        return Mage(nama_bersih)
    if kode in ("3", "assassin"):
        return Assassin(nama_bersih)
    return Knight(nama_bersih)