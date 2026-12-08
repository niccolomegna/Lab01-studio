import random

# Costanti del gioco
CODICE_MIN = 1
CODICE_MAX = 50
TENTATIVI_BASE = 6
TENTATIVI_MIN = 3
MAX_LIVELLO = 3


def dai_indizio(tentativo, codice):
    """Restituisce un indizio confrontando il tentativo con il codice segreto"""
    # TODO
    if tentativo > codice:
        indizio  = "Più basso"
    else:
        indizio  = "Più alto"

    return indizio



def stampa_tentativi(n, usati):
    """Stampa la riga dei tentativi: O = disponibile, X = già usato"""
    # TODO
    riga_tentativi = []

    for i in range(n):
        if i < usati:
            riga_tentativi.append("X")
        else:
            riga_tentativi.append("O")

    print(" ".join(riga_tentativi))



def gestisci_livello(livello):
    """ Gestisce un singolo livello del gioco.
    Ritorna:
    * True se il giocatore indovina il codice
    * False se il giocatore esaurisce i tentativi.

    NB: Le funzioni dai_indizio() e stampa_tentativi() vanno chiamate dentro questa funzione
    """

    # Inizializzazioni
    n = TENTATIVI_BASE - livello
    if n < TENTATIVI_MIN:
        n = TENTATIVI_MIN

    codice = random.randint(CODICE_MIN, CODICE_MAX)
    usati = 0

    # TODO
    indovinato = False

    print(f"\nLivello {livello}) {n} tentativi")

    while usati < n and indovinato == False:
        stampa_tentativi(n, usati)

        tentativo = int(input("Tentativo: "))
        usati += 1

        if not CODICE_MIN <= tentativo <= CODICE_MAX:
            print(f"Ricordati che il codice è tra {CODICE_MIN} e {CODICE_MAX}")
        elif codice == tentativo:
            indovinato = True
            print("Accesso consentito!")
        else:
            print(dai_indizio(tentativo, codice))

    if indovinato is False:
        print("GAME OVER: tentativi esauriti!")
        stampa_tentativi(n, usati)

    return indovinato


def main():
    print("=== Benvenuto in Vault Code ===")
    livello = 0

    while livello <= MAX_LIVELLO:
        completato = gestisci_livello(livello)
        if completato:
            livello += 1
        else:
            break


if __name__ == "__main__":
    main()
