# Vizsgafeladat — Amőba Projekt (3x3 és 4x4)

Egyszerű, konzolban futó, kétjátékos (`X` és `O`) Python amőba játék, átlátható commit-történettel és sor végi magyar kommentekkel.

## Fájlok
- `amoba.py` — 3×3-as alapjáték (`MERET = 3`, `tabla_letrehozasa`, `tabla_kirajzolasa`, `lepes_bekerese`, `kovetkezo_jatekos`, `nyertes_ellenorzes`, `dontetlen_ellenorzes`, `jatek`).
- `amoba_4x4.py` — 4×4-es változat (`MERET = 4`, `0..3` koordináták, dinamikus kirajzolás, 4 egyforma jel szükséges a győzelemhez).

## Futtatás
```bash
python amoba.py
python amoba_4x4.py

Felépítés
MERET konstans és tabla_letrehozasa()
tabla_kirajzolasa()
lepes_bekerese() (tartomány- és foglaltságellenőrzéssel)
kovetkezo_jatekos()
nyertes_ellenorzes() és dontetlen_ellenorzes()
jatek() főciklus és if __name__ == "__main__": belépési pont

