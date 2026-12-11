"""
Modul: models/character.py
Penanggung Jawab: Bintang Amelia Putri (2021912025005)
Konsep OOP: Parent Class, Constructor (__init__), Encapsulation (private & protected attributes)
"""


class Character:
    """Parent class dasar untuk seluruh entitas petarung di arena."""

    def __init__(self, nama: str, hp: int, attack_power: int):
        self.nama = nama                      # Public attribute
        self.__hp = hp                        # Private attribute (Encapsulation)
        self.__max_hp = hp                    # Private attribute (Encapsulation)
        self._attack_power = attack_power     # Protected attribute

    def get_hp(self) -> int:
        """Mengembalikan nilai HP saat ini."""
        return self.__hp

    def get_max_hp(self) -> int:
        """Mengembalikan nilai maksimum HP."""
        return self.__max_hp

    def get_attack_power(self) -> int:
        """Mengembalikan nilai attack power saat ini."""
        return self._attack_power

    def terima_damage(self, damage: int) -> int:
        """Mengurangi HP secara aman agar tidak bernilai negatif."""
        damage_aktual = max(0, int(damage))
        self.__hp = max(0, self.__hp - damage_aktual)
        return damage_aktual

    def pulihkan_hp(self, jumlah: int) -> int:
        """Memulihkan HP tanpa melewati batas maksimum HP."""
        hp_sebelum = self.__hp
        self.__hp = min(self.__max_hp, self.__hp + max(0, int(jumlah)))
        return self.__hp - hp_sebelum

    def is_alive(self) -> bool:
        """Mengecek apakah karakter masih bertahan hidup."""
        return self.__hp > 0

    def serang(self, target: "Character") -> dict:
        """Method dasar serangan yang akan di-override oleh child class."""
        target.terima_damage(self._attack_power)
        return {
            "aksi": "Serangan Dasar",
            "damage": self._attack_power,
            "berhasil": True,
            "pesan": f"{self.nama} menyerang {target.nama} sebesar {self._attack_power} DMG."
        }
