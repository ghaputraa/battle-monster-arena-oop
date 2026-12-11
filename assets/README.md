# Aset Visual & Audio — Battle Monster Arena (V2)

1. **Grafis Vektor Prosedural 2D (`ui/gui_tkinter.py`):**
   Seluruh sprite karakter (*Ksatria*, *Penyihir*, *Assassin*, *Goblin Penjaga*, *Orc Lapis Baja*, serta *Boss Ignis Naga Api* fase normal & *Rage Mode*), latar arena, animasi *tweening*, dan efek partikel percikan dirender langsung menggunakan `tkinter.Canvas` bawaan Python.
2. **Efek Suara Retro (`ui/sound_fx.py`):**
   Efek audio pertarungan (tebasan pedang, ledakan sihir, penyembuhan, transaksi toko, serta fanfare kemenangan/kekalahan) dibangkitkan melalui modul standar sistem (`winsound` pada Windows / terminal bell lintas-platform) tanpa instalasi library pihak ketiga.