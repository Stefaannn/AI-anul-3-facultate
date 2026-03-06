import numpy as np

def incarca_imagini(cale_fisier):
    imagini = []
    try:
        with open(cale_fisier, 'r') as fisier:
            toate_liniile = fisier.readlines()
        
        linii_date = toate_liniile[21:] # ignore la primele 21, text aiurea (antet)

        for i in range(0, len(linii_date), 33): # 32 de randuri + eticheta
            linii_imagine = linii_date[i : i + 32]
            if len(linii_imagine) == 32:
                date_imagine = [] #lista temp pentru o imag
                for linie in linii_imagine:
                    linie_curatata = linie.strip() #curata linia (de ex \n)
                    if linie_curatata: 
                        date_imagine.append(list(map(int, list(linie_curatata))))
                if len(date_imagine) == 32:
                    imagini.append(np.array(date_imagine))
        
        return imagini
        
    except FileNotFoundError:
        print(f"EROARE: Fisierul nu a fost gasit la '{cale_fisier}'")
        print("Actualizeaza CALEA-CATRE-FISIER.")
        return None
    except Exception as e:
        print(f"A aparut o eroare în timpul citirii fisierului: {e}")
        print("Verifică dacă fisierul nu este corupt.")
        return None

def scaleaza_imaginea(imagine_32x32):
    imagine_16x16 = np.zeros((16, 16), dtype=int)
    for i in range(16):
        for j in range(16):
            rand_start = i * 2
            coloana_start = j * 2
            fereastra = imagine_32x32[rand_start : rand_start + 2, 
                                      coloana_start : coloana_start + 2]
            numar_de_zero = np.count_nonzero(fereastra == 0)
            if numar_de_zero >= 3:
                imagine_16x16[i, j] = 0
            else:
                imagine_16x16[i, j] = 1
    return imagine_16x16

CALEA_CATRE_FISIER = r"C:/Users/solze/Desktop/optdigits-orig.tra" 

toate_imaginile = incarca_imagini(CALEA_CATRE_FISIER)
if toate_imaginile:
    
    print(f"Am incarcat cu succes {len(toate_imaginile)} imagini.")
    
    imaginea_32 = toate_imaginile[0]
    
    imaginea_16 = scaleaza_imaginea(imaginea_32)
    
    print("\n--- Matricea scalata (16x16) ---")
    print(imaginea_16)
    
    print(f"\nDimensiunea noii matrice: {imaginea_16.shape}")

else:
    print("Nu s-au putut inccrca imaginile. Programul se va opri.")