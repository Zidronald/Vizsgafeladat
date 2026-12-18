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


def lepes_bekerese(tabla, jatekos):  # Bekéri és ellenőrzi az aktuális játékos lépését.
    while True:  # Addig ismétel, amíg érvényes, szabad mezőt nem ad meg.
        try:  # Elkapja a hibás (nem szám) bemeneteket.
            bejovo = input(f"'{jatekos}' lépése (sor oszlop, pl. 0 1): ")  # Bekéri a koordinátákat egy sorban.
            sor, oszlop = map(int, bejovo.split())  # Szétválasztja a szöveget, és két egésszé alakítja.
            if 0 <= sor <= 2 and 0 <= oszlop <= 2:  # Ellenőrzi, hogy a 3x3-as táblán belül van-e.
                if tabla[sor][oszlop] == " ":  # Ellenőrzi, hogy üres-e a kiválasztott mező.
                    tabla[sor][oszlop] = jatekos  # Beírja a játékos jelét ('X' vagy 'O') a táblába.
                    break  # Kilép a ciklusból, mert a lépés érvényes volt.
                print("⚠️ Ez a mező már foglalt!")  # Figyelmeztetés foglalt mező esetén.
            else:  # Ha a számok nem 0, 1 vagy 2.
                print("⚠️ 0, 1 vagy 2 közötti számokat adj meg!")  # Figyelmeztetés tartományhibánál.
        except ValueError:  # Ha nem két egész számot adott meg.
            print("⚠️ Érvénytelen formátum! Példa: 1 2")  # Segítő hibaüzenet.


def kovetkezo_jatekos(jatekos):  # Meghatározza, ki következik a következő körben.
    return "O" if jatekos == "X" else "X"  # Ha 'X' volt, 'O' lesz; ha 'O' volt, 'X' lesz.


def nyertes_ellenorzes(tabla, jatekos):  # Ellenőrzi, hogy a megadott játékos nyert-e.
    for i in range(3):  # Végigmegy a sor- és oszlopindexeken (0, 1, 2).
        if all(tabla[i][j] == jatekos for j in range(3)):  # Sor ellenőrzése: mindhárom mező a játékosé?
            return True  # Ha igen, győzelem.
        if all(tabla[j][i] == jatekos for j in range(3)):  # Oszlop ellenőrzése: mindhárom mező a játékosé?
            return True  # Ha igen, győzelem.
    if tabla[0][0] == jatekos and tabla[1][1] == jatekos and tabla[2][2] == jatekos:  # Főátló ellenőrzése.
        return True  # Ha igen, győzelem.
    if tabla[0][2] == jatekos and tabla[1][1] == jatekos and tabla[2][0] == jatekos:  # Mellékátló ellenőrzése.
        return True  # Ha igen, győzelem.
    return False  # Ha egyik irányban sincs meg a 3 egyforma jel.


def dontetlen_ellenorzes(tabla):  # Ellenőrzi, hogy megtelt-e a tábla (döntetlen).
    return all(tabla[sor][oszlop] != " " for sor in range(3) for oszlop in range(3))  # Igaz, ha nincs üres mező.


def jatek():  # A 3x3-as amőba játék főciklusa.
    tabla = tabla_letrehozasa()  # Létrehozza az üres 3x3-as táblát.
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
    jatek()  # Elindítja a 3x3-as amőba játékot.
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


def lepes_bekerese(tabla, jatekos):  # Bekéri és ellenőrzi az aktuális játékos lépését.
    while True:  # Addig ismétel, amíg érvényes, szabad mezőt nem ad meg.
        try:  # Elkapja a hibás (nem szám) bemeneteket.
            bejovo = input(f"'{jatekos}' lépése (sor oszlop, pl. 0 1): ")  # Bekéri a koordinátákat egy sorban.
            sor, oszlop = map(int, bejovo.split())  # Szétválasztja a szöveget, és két egésszé alakítja.
            if 0 <= sor <= 2 and 0 <= oszlop <= 2:  # Ellenőrzi, hogy a 3x3-as táblán belül van-e.
                if tabla[sor][oszlop] == " ":  # Ellenőrzi, hogy üres-e a kiválasztott mező.
                    tabla[sor][oszlop] = jatekos  # Beírja a játékos jelét ('X' vagy 'O') a táblába.
                    break  # Kilép a ciklusból, mert a lépés érvényes volt.
                print("⚠️ Ez a mező már foglalt!")  # Figyelmeztetés foglalt mező esetén.
            else:  # Ha a számok nem 0, 1 vagy 2.
                print("⚠️ 0, 1 vagy 2 közötti számokat adj meg!")  # Figyelmeztetés tartományhibánál.
        except ValueError:  # Ha nem két egész számot adott meg.
            print("⚠️ Érvénytelen formátum! Példa: 1 2")  # Segítő hibaüzenet.


def kovetkezo_jatekos(jatekos):  # Meghatározza, ki következik a következő körben.
    return "O" if jatekos == "X" else "X"  # Ha 'X' volt, 'O' lesz; ha 'O' volt, 'X' lesz.


def nyertes_ellenorzes(tabla, jatekos):  # Ellenőrzi, hogy a megadott játékos nyert-e.
    for i in range(3):  # Végigmegy a sor- és oszlopindexeken (0, 1, 2).
        if all(tabla[i][j] == jatekos for j in range(3)):  # Sor ellenőrzése: mindhárom mező a játékosé?
            return True  # Ha igen, győzelem.
        if all(tabla[j][i] == jatekos for j in range(3)):  # Oszlop ellenőrzése: mindhárom mező a játékosé?
            return True  # Ha igen, győzelem.
    if tabla[0][0] == jatekos and tabla[1][1] == jatekos and tabla[2][2] == jatekos:  # Főátló ellenőrzése.
        return True  # Ha igen, győzelem.
    if tabla[0][2] == jatekos and tabla[1][1] == jatekos and tabla[2][0] == jatekos:  # Mellékátló ellenőrzése.
        return True  # Ha igen, győzelem.
    return False  # Ha egyik irányban sincs meg a 3 egyforma jel.


def dontetlen_ellenorzes(tabla):  # Ellenőrzi, hogy megtelt-e a tábla (döntetlen).
    return all(tabla[sor][oszlop] != " " for sor in range(3) for oszlop in range(3))  # Igaz, ha nincs üres mező.


if __name__ == "__main__":  # Csak közvetlen futtatáskor indul el a teszt.
    teszt_tabla = tabla_letrehozasa()  # Üres tábla létrehozása.
    teszt_tabla[0][0] = "X"  # Teszt: első sor, első mező.
    teszt_tabla[0][1] = "X"  # Teszt: első sor, második mező.
    teszt_tabla[0][2] = "X"  # Teszt: első sor, harmadik mező.
    tabla_kirajzolasa(teszt_tabla)  # Kirajzolja a tesztállást.
    print("X nyert?", nyertes_ellenorzes(teszt_tabla, "X"))  # Kiírja a győzelemellenőrzés eredményét.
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


def lepes_bekerese(tabla, jatekos):  # Bekéri és ellenőrzi az aktuális játékos lépését.
    while True:  # Addig ismétel, amíg érvényes, szabad mezőt nem ad meg.
        try:  # Elkapja a hibás (nem szám) bemeneteket.
            bejovo = input(f"'{jatekos}' lépése (sor oszlop, pl. 0 1): ")  # Bekéri a koordinátákat egy sorban.
            sor, oszlop = map(int, bejovo.split())  # Szétválasztja a szöveget, és két egésszé alakítja.
            if 0 <= sor <= 2 and 0 <= oszlop <= 2:  # Ellenőrzi, hogy a 3x3-as táblán belül van-e.
                if tabla[sor][oszlop] == " ":  # Ellenőrzi, hogy üres-e a kiválasztott mező.
                    tabla[sor][oszlop] = jatekos  # Beírja a játékos jelét ('X' vagy 'O') a táblába.
                    break  # Kilép a ciklusból, mert a lépés érvényes volt.
                print("⚠️ Ez a mező már foglalt!")  # Figyelmeztetés foglalt mező esetén.
            else:  # Ha a számok nem 0, 1 vagy 2.
                print("⚠️ 0, 1 vagy 2 közötti számokat adj meg!")  # Figyelmeztetés tartományhibánál.
        except ValueError:  # Ha nem két egész számot adott meg.
            print("⚠️ Érvénytelen formátum! Példa: 1 2")  # Segítő hibaüzenet.


def kovetkezo_jatekos(jatekos):  # Meghatározza, ki következik a következő körben.
    return "O" if jatekos == "X" else "X"  # Ha 'X' volt, 'O' lesz; ha 'O' volt, 'X' lesz.


if __name__ == "__main__":  # Csak közvetlen futtatáskor indul el a teszt.
    aktualis_tabla = tabla_letrehozasa()  # Létrehozza az üres 3x3-as táblát.
    jatekos = "X"  # A kezdő játékos beállítása.
    tabla_kirajzolasa(aktualis_tabla)  # Kirajzolja a kiinduló táblát.
    lepes_bekerese(aktualis_tabla, jatekos)  # Teszteli az első lépésbekérést.
    tabla_kirajzolasa(aktualis_tabla)  # Megmutatja a frissített táblát.

