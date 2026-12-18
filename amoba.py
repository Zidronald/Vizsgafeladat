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



def lepes_bekerese(tabla, jatekos):  # Bekéri és ellenőrzi az aktuális játékos lépését.
    meret = len(tabla)  # A tábla felső határa a tartományellenőrzéshez.
    while True:  # Addig ismétel, amíg érvényes, szabad mezőt nem ad meg.
        try:  # Elkapja a hibás (nem szám) bemeneteket.
            bejovo = input(f"'{jatekos}' lépése (sor oszlop, pl. 0 1): ")  # Bekéri a koordinátákat egy sorban.
            sor, oszlop = map(int, bejovo.split())  # Szétválasztja a szöveget, és két egésszé alakítja.
            if 0 <= sor < meret and 0 <= oszlop < meret:  # Ellenőrzi, hogy a táblán belül van-e.
                if tabla[sor][oszlop] == " ":  # Ellenőrzi, hogy üres-e a kiválasztott mező.
                    tabla[sor][oszlop] = jatekos  # Beírja a játékos jelét ('X' vagy 'O') a táblába.
                    break  # Kilép a ciklusból, mert a lépés érvényes volt.
                print("⚠️ Ez a mező már foglalt!")  # Figyelmeztetés foglalt mező esetén.
            else:  # Ha a számok kívül esnek az érvényes tartományon.
                print(f"⚠️ 0 és {meret - 1} közötti számokat adj meg!")  # Figyelmeztetés tartományhibánál.
        except ValueError:  # Ha nem két egész számot adott meg.
            print("⚠️ Érvénytelen formátum! Példa: 1 2")  # Segítő hibaüzenet.



def kovetkezo_jatekos(jatekos):  # Meghatározza, ki következik a következő körben.
    return "O" if jatekos == "X" else "X"  # Ha 'X' volt, 'O' lesz; ha 'O' volt, 'X' lesz.



def nyertes_ellenorzes(tabla, jatekos):  # Ellenőrzi, hogy a megadott játékos nyert-e.
    meret = len(tabla)  # A tábla mérete.
    for i in range(meret):  # Végigmegy a sor- és oszlopindexeken.
        if all(tabla[i][j] == jatekos for j in range(meret)):  # Sor ellenőrzése: mindegyik mező a játékosé?
            return True  # Ha igen, győzelem.
        if all(tabla[j][i] == jatekos for j in range(meret)):  # Oszlop ellenőrzése: mindegyik mező a játékosé?
            return True  # Ha igen, győzelem.
    if all(tabla[i][i] == jatekos for i in range(meret)):  # Főátló ellenőrzése.
        return True  # Ha igen, győzelem.
    if all(tabla[i][meret - 1 - i] == jatekos for i in range(meret)):  # Mellékátló ellenőrzése.
        return True  # Ha igen, győzelem.
    return False  # Ha egyik irányban sincs meg a teljes sorozat.


def dontetlen_ellenorzes(tabla):  # Ellenőrzi, hogy megtelt-e a tábla (döntetlen).
    meret = len(tabla)  # A tábla mérete.
    return all(  # Igaz, ha a táblán egyetlen üres mező sem maradt.
        tabla[sor][oszlop] != " "  # Vizsgálja, hogy nem szóköz-e az adott mező.
        for sor in range(meret)  # Végigmegy a sorokon.
        for oszlop in range(meret)  # Végigmegy az oszlopokon.
    )



def jatek():  # A 3x3-as amőba játék főciklusa.
    tabla = tabla_letrehozasa()  # Létrehozza az üres játéktáblát.
    jatekos = "X"  # Az 'X' játékos kezd.
    print("🎮 Amőba 3x3 játék indult!")  # Üdvözlő üzenet.
    while True:  # Addig fut, amíg valaki nem nyer vagy döntetlen nem lesz.
        tabla_kirajzolasa(tabla)  # Kirajzolja a tábla aktuális állását.
        lepes_bekerese(tabla, jatekos)  # Bekéri és beírja az aktuális játékos lépését.
        if nyertes_ellenorzes(tabla, jatekos):  # Megnézi, nyert-e az aktuális játékos.
            tabla_kirajzolasa(tabla)  # Megmutatja a győztes táblát.
            print(f"🏆 Gratulálunk, '{jatekos}' nyert!")  # Kiírja a győztest.
            break  # Kilép a játékból.
        if dontetlen_ellenorzes(tabla):  # Megnézi, betelt-e a tábla nyertes nélkül.
            tabla_kirajzolasa(tabla)  # Megmutatja a teli táblát.
            print("🤝 Döntetlen!")  # Kiírja a döntetlent.
            break  # Kilép a játékból.
        jatekos = kovetkezo_jatekos(jatekos)  # Átvált a másik játékosra.


if __name__ == "__main__":  # Csak közvetlen futtatáskor indítja el a játékot.
    jatek()  # Elindítja az amőba játékot.
