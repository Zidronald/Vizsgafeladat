MERET = 3  # A játéktábla mérete (3x3-as pálya).


def tabla_letrehozasa(meret=MERET):  # Létrehozza a megadott méretű, üres játéktáblát.
    return [[" " for _ in range(meret)] for _ in range(meret)]  # 3x3-as lista, csupa szóköz (" ") elemmel.



def tabla_kirajzolasa(tabla):  # Kirajzolja a táblát sorszámokkal a konzolra.
    meret = len(tabla)  # Meghatározza a tábla aktuális méretét.
    print("\n  " + "   ".join(str(i) for i in range(meret)))  # Kiírja az oszlopfejlécet (0, 1, 2).
    for sor_index in range(meret):  # Végigmegy a sorokon.
        sor_szoveg = " | ".join(tabla[sor_index])  # Összefűzi az adott sor elemeit " | " elválasztóval.
        print(f"{sor_index} {sor_szoveg}")  # Kiírja a sorszámot és a formázott sort.
        if sor_index < meret - 1:  # Ha még nem az utolsó sorban vagyunk...
            print("  " + "-" * (meret * 4 - 3))  # ...vízszintes elválasztó vonalat rajzol a sorok közé.
    print()  # Üres sort nyomtat a jobb olvashatóság érdekében.



