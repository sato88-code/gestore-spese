# import delle librerie che mi serviranno
import csv
import os
import time
from datetime import datetime

# prendiamo la data nel momento in cui l'utente apre il nostro programma
adesso = datetime.now()
data_corrente=adesso.strftime("%d-%m-%Y")


# diamo il benveuto all'utente
print("Ciao!")
print("-----------------------")
print("     GESTORE SPESE     ")
print("-----------------------")


# chiediamo cosa ha comprato, cosi da poter dare un nome 
print("ti chiedo di dirmi")
cosa = input("cosa hai comprato? \n")

# chiediamo il prezzo e lo convertiamo per renderlo leggibile
time.sleep(0.5)
print("perfetto, quanto hai pagato", cosa,"?")
prezzo = input("\n").replace(',','.')
prezzo = float(prezzo)

# iniziamo a gestire le nostre variabili per salvare iin un file

file_esiste = os.path.exists("spese.csv")

with open("spese.csv", "a", newline="") as file:
    scrittore = csv.writer(file)
    if not file_esiste:
        scrittore.writerow(["Data","Descrizione","Prezzo"])
    scrittore.writerow([data_corrente,cosa,prezzo])

scelta = input("Vuoi vedere il totale delle spese registrate? (s/n): ")
if scelta == "s":
    totale = 0
    # 2. Apro il file in LEttura ('r')
    with open("spese.csv", "r") as file:
        lettore = csv.reader(file)
        # 3. Salto l'intestazione (altrimenti cerca di sommare la parola "Prezzo")
        next(lettore)
        # 4. Ciclo for per leggere tutte le righe
        for riga in lettore:
            # La riga è una lista tipo ['14-11-2025', 'Pizza', '12.5']
            # Il prezzo è all'indice 2
            prezzo_riga = float(riga[2]) 
            totale += prezzo_riga # Aggiungo al salvadanaio

    print(f"--> Il totale speso finora è: {totale} Euro")
