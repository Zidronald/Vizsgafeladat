def tabla_letrehozasa():  # Létrehozza a függvényt, ami az üres játéktáblát állítja elő.
    return [[" " for _ in range(3)] for _ in range(3)]  # 3x3-as lista, csupa szóköz (" ") elemmel.


def tabla_kirajzolasa(tabla):  # Létrehozza a függvényt, ami kiírja a táblát a konzolra.
    print("\n  0   1   2")  # Kiírja az oszlopok sorszámát (0, 1, 2) a tábla fölé.
    for sor_index in range(3):  # Végigmegy a 3 soron (0, 1, 2).
        sor_szoveg = " | ".join(tabla[sor_index])  # Összefűzi az adott sor elemeit " | " elválasztóval.
        print(f"{sor_index} {sor_szoveg}")  # Kiírja a sorszámot és a formázott sort.
        if sor_index < 2:  # Ha még nem az utolsó sorban vagyunk...
            print("  ---------")  # ...akkor vízszintes elválasztó vonalat rajzol a sorok közé.
    print()  # Üres sort nyomtat a jobb olvashatóság érdekében.


if __name__ == "__main__":  # Csak akkor fut le, ha közvetlenül ezt a fájlt indítjuk el.
    aktualis_tabla = tabla_letrehozasa()  # Meghívja a táblakészítő függvényt, és elmenti az eredményt.
    tabla_kirajzolasa(aktualis_tabla)  # Kirajzolja az üres 3x3-as táblát a képernyőre.
