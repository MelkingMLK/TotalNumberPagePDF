import os
from PyPDF2 import PdfReader

cartella=input("Direcotry path")

totale_pagine = 0

for nome_file in os.listdir(cartella):
    if nome_file.endswith(".pdf"):
        percorso = os.path.join(cartella, nome_file)
        reader = PdfReader(percorso)
        num_pagine = len(reader.pages)
        totale_pagine += num_pagine

print(f"\nTotale pagine: {totale_pagine}")