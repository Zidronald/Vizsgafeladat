MERET = 3  # A játéktábla mérete (3x3-as pálya).


def tabla_letrehozasa(meret=MERET):  # Létrehozza a megadott méretű, üres játéktáblát.
    return [[" " for _ in range(meret)] for _ in range(meret)]  # 3x3-as lista, csupa szóköz (" ") elemmel.
