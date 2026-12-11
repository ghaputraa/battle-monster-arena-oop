"""
Modul: core/score_manager.py
Penanggung Jawab: Aisyah Alidawati (2021912025001)
Konsep OOP: Encapsulation (private attribute __skor) & File Handling JSON
"""

import json
import os
from datetime import datetime


class ScoreManager:
    """Mengelola skor pertarungan, kenaikan stage/level, dan penyimpanan highscore JSON."""

    def __init__(self, file_path: str = "data/highscore.json"):
        self.__skor = 0                  # Private attribute (Encapsulation)
        self.level = 1                   # Public attribute (Stage saat ini)
        self.monster_dikalahkan = 0
        self.file_path = file_path
        self._pastikan_file_ada()

    def _pastikan_file_ada(self) -> None:
        """Membuat folder dan file JSON bawaan jika belum tersedia."""
        folder = os.path.dirname(self.file_path)
        if folder and not os.path.exists(folder):
            os.makedirs(folder, exist_ok=True)
        if not os.path.exists(self.file_path):
            with open(self.file_path, "w", encoding="utf-8") as f:
                json.dump([], f, indent=2)

    def get_skor(self) -> int:
        """Getter untuk membaca nilai skor private."""
        return self.__skor

    def tambah_skor(self, poin: int) -> int:
        """Menambahkan poin ke skor secara tervalidasi."""
        if poin > 0:
            self.__skor += poin
        return self.__skor

    def naik_level(self) -> int:
        """Menaikkan stage/level permainan setelah monster dikalahkan."""
        self.monster_dikalahkan += 1
        self.level += 1
        return self.level

    def simpan_highscore(self, nama_pemain: str, status_akhir: str) -> list:
        """Menyimpan hasil skor ke file JSON dan mengembalikan 5 peringkat teratas."""
        riwayat = self.muat_highscore()
        riwayat.append({
            "nama": nama_pemain,
            "skor": self.__skor,
            "stage": self.level,
            "monster_dikalahkan": self.monster_dikalahkan,
            "status": status_akhir,
            "waktu": datetime.now().strftime("%Y-%m-%d %H:%M")
        })
        # Urutkan dari skor tertinggi ke terendah, ambil top 5
        riwayat.sort(key=lambda item: item["skor"], reverse=True)
        riwayat = riwayat[:5]

        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(riwayat, f, indent=2, ensure_ascii=False)
        return riwayat

    def muat_highscore(self) -> list:
        """Membaca daftar riwayat skor tertinggi dari file JSON."""
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, FileNotFoundError):
            return []
