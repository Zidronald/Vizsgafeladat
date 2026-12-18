# Vizsgafeladat — Amőba Projekt (3x3 és 4x4)

Egyszerű, konzolban futó, kétjátékos (`X` és `O`) Python amőba játék, átlátható commit-történettel és sor végi magyar kommentekkel.

## Fájlok
- `amoba.py` — 3×3-as alapjáték (`MERET = 3`, `tabla_letrehozasa`, `tabla_kirajzolasa`, `lepes_bekerese`, `kovetkezo_jatekos`, `nyertes_ellenorzes`, `dontetlen_ellenorzes`, `jatek`).
- `amoba_4x4.py` — 4×4-es változat (`MERET = 4`, `0..3` koordináták, dinamikus kirajzolás, 4 egyforma jel szükséges a győzelemhez).

## Futtatás
```cmd
python amoba.py
python amoba_4x4.py
```

## Felépítés
1. MERET konstans és tabla_letrehozasa()
2. tabla_kirajzolasa()
3 .lepes_bekerese() (tartomány- és foglaltságellenőrzéssel)
4. kovetkezo_jatekos()
5. nyertes_ellenorzes() és dontetlen_ellenorzes()
6. jatek() főciklus és if __name__ == "__main__": belépési pont
