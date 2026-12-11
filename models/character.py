"""
Modul: models/character.py
Penanggung Jawab: Bintang Amelia Putri (2021912025005)
Konsep OOP: Parent Class, Constructor (__init__), Encapsulation, & Status Effects (Burn/Stun/Guard)
"""


class Character:
    """Parent class dasar untuk seluruh entitas petarung di arena."""

    def __init__(self, nama: str, hp: int, attack_power: int):
        self.nama = nama                      # Public attribute
        self.__hp = hp                        # Private attribute (Encapsulation)
        self.__max_hp = hp                    # Private attribute (Encapsulation)
        self._attack_power = attack_power     # Protected attribute
        self.sedang_bertahan = False          # Status Guard (mengurangi damage 60%)
        self.burn_turns = 0                   # Sisa giliran efek luka bakar (Burn)
        self.burn_damage = 0                  # Damage per giliran akibat Burn
        self.stunned = False                  # Status Stun (kehilangan 1 giliran)

    def get_hp(self) -> int:
        return self.__hp

    def get_max_hp(self) -> int:
        return self.__max_hp

    def get_attack_power(self) -> int:
        return self._attack_power

    def tingkatkan_max_hp(self, tambahan: int) -> int:
        """Menambah kapasitas Max HP (digunakan saat upgrade di Armory Shop)."""
        if tambahan > 0:
            self.__max_hp += tambahan
            self.__hp += tambahan
        return self.__max_hp

    def tingkatkan_attack(self, tambahan: int) -> int:
        """Menambah kekuatan serangan (digunakan saat upgrade senjata di Armory Shop)."""
        if tambahan > 0:
            self._attack_power += tambahan
        return self._attack_power

    def terima_damage(self, damage: int, abaikan_guard: bool = False) -> int:
        """Mengurangi HP secara aman dengan memperhitungkan status Guard."""
        dmg = max(0, int(damage))
        if self.sedang_bertahan and not abaikan_guard and dmg > 0:
            dmg = max(1, int(round(dmg * 0.40)))
        self.__hp = max(0, self.__hp - dmg)
        return dmg

    def pulihkan_hp(self, jumlah: int) -> int:
        """Memulihkan HP tanpa melewati batas maksimum HP."""
        hp_sebelum = self.__hp
        self.__hp = min(self.__max_hp, self.__hp + max(0, int(jumlah)))
        return self.__hp - hp_sebelum

    def terapkan_burn(self, durasi: int, damage_per_turn: int) -> None:
        self.burn_turns = max(self.burn_turns, durasi)
        self.burn_damage = max(self.burn_damage, damage_per_turn)

    def proses_status_awal_giliran(self) -> list:
        """Memproses efek Burn di awal giliran karakter."""
        catatan = []
        if self.burn_turns > 0 and self.is_alive():
            dmg_burn = self.terima_damage(self.burn_damage, abaikan_guard=True)
            self.burn_turns -= 1
            catatan.append(
                f"🔥 {self.nama} terkena efek BURN sebesar {dmg_burn} DMG! (Sisa {self.burn_turns} giliran)"
            )
        return catatan

    def is_alive(self) -> bool:
        return self.__hp > 0

    def serang(self, target: "Character") -> dict:
        dmg = target.terima_damage(self._attack_power)
        return {
            "aksi": "Serangan Dasar",
            "damage": dmg,
            "berhasil": True,
            "pesan": f"{self.nama} menyerang {target.nama} sebesar {dmg} DMG."
        }