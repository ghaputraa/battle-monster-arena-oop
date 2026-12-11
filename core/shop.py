"""
Modul: core/shop.py
Konsep OOP: Composition & Inventory Upgrade System (Armory Shop antar-stage)
"""


class ArmoryShop:
    """Mengelola katalog peningkatan peralatan & item pemulihan antar-stage."""

    KATALOG = [
        {
            "kode": "1",
            "nama": "Asah Pedang / Tongkat (+6 ATK)",
            "harga": 45,
            "deskripsi": "Meningkatkan kekuatan serangan permanen +6 ATK."
        },
        {
            "kode": "2",
            "nama": "Tempa Zirah Baja (+25 Max HP)",
            "harga": 45,
            "deskripsi": "Menambah batas maksimum & HP saat ini sebesar +25 HP."
        },
        {
            "kode": "3",
            "nama": "Super Potion (+80 HP)",
            "harga": 35,
            "deskripsi": "Menambah 1 stok Super Potion pemulih +80 HP."
        },
        {
            "kode": "4",
            "nama": "Kristal Mana (+20 Max Mana)",
            "harga": 40,
            "deskripsi": "Menambah kapasitas maksimum Mana +20 & memulihkan Mana penuh."
        }
    ]

    @classmethod
    def beli_item(cls, player, kode: str) -> dict:
        item = next((i for i in cls.KATALOG if i["kode"] == str(kode).strip()), None)
        if not item:
            return {"berhasil": False, "pesan": "Kode item tidak ditemukan."}

        if player.gold < item["harga"]:
            return {
                "berhasil": False,
                "pesan": f"Gold tidak cukup! Butuh {item['harga']} Gold (Gold kamu: {player.gold})."
            }

        player.gold -= item["harga"]
        if item["kode"] == "1":
            player.tingkatkan_attack(6)
        elif item["kode"] == "2":
            player.tingkatkan_max_hp(25)
        elif item["kode"] == "3":
            player.super_potion_count += 1
        elif item["kode"] == "4":
            player.max_mana += 20
            player.mana = player.max_mana

        return {
            "berhasil": True,
            "pesan": f"✅ Berhasil membeli {item['nama']}! Sisa Gold: {player.gold}."
        }