"""
Modul: ui/sound_fx.py
Efek audio retro lintas-platform tanpa dependensi pihak ketiga (winsound di Windows / terminal bell di Linux/macOS).
"""

import sys
import threading


class SoundFX:
    """Menghasilkan efek suara sederhana secara asynchronous agar tidak memblokir animasi GUI."""

    def __init__(self, aktif: bool = True):
        self.aktif = aktif
        self._winsound = None
        if sys.platform.startswith("win"):
            try:
                import winsound
                self._winsound = winsound
            except ImportError:
                self._winsound = None

    def _play_seq(self, nada_list: list) -> None:
        if not self.aktif:
            return
        if self._winsound:
            for freq, dur in nada_list:
                try:
                    self._winsound.Beep(freq, dur)
                except Exception:
                    pass
        else:
            try:
                sys.stdout.write("\a")
                sys.stdout.flush()
            except Exception:
                pass

    def mainkan(self, jenis: str) -> None:
        pola = {
            "attack": [(520, 60), (680, 70)],
            "skill": [(440, 60), (660, 70), (880, 110)],
            "heal": [(523, 70), (659, 70), (784, 100)],
            "guard": [(330, 80), (392, 90)],
            "hit": [(220, 90), (165, 110)],
            "shop": [(659, 60), (880, 110)],
            "win": [(523, 90), (659, 90), (784, 90), (1046, 220)],
            "lose": [(392, 130), (330, 130), (261, 260)],
        }
        nada = pola.get(jenis, [(440, 60)])
        threading.Thread(target=self._play_seq, args=(nada,), daemon=True).start()