import numpy as np

carti = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
target_suma = 36
target_produs = 360
marime_populatie = 50
numar_generatii = 1000
rata_mutatie = 0.05

populatie = np.random.randint(0, 2, (marime_populatie, 10))

best_cromozom_global = None
min_eroare_global = float('inf')

for gen in range(numar_generatii):
    valori_eroare = []
    fitness = []
    
    for cromozom in populatie:
        pachet_1 = carti[cromozom == 0]
        pachet_2 = carti[cromozom == 1]
        
        suma = np.sum(pachet_1) if len(pachet_1) > 0 else 0
        produs = np.prod(pachet_2) if len(pachet_2) > 0 else 0
        
        eroare = abs(suma - target_suma) + abs(produs - target_produs)
        valori_eroare.append(eroare)
        fitness.append(1 / (1 + eroare))

    valori_eroare = np.array(valori_eroare)
    fitness = np.array(fitness)
    
    index_best = np.argmin(valori_eroare)
    eroare_curenta = valori_eroare[index_best]
    
    if eroare_curenta < min_eroare_global:
        min_eroare_global = eroare_curenta
        best_cromozom_global = populatie[index_best].copy()
        
    if min_eroare_global == 0:
        print(f"Solutie perfecta gasita in generatia {gen}!")
        break

    probabilitati = fitness / np.sum(fitness)
    parinti_indecsi = np.random.choice(marime_populatie, size=marime_populatie, p=probabilitati)
    parinti = populatie[parinti_indecsi]
    
    noua_populatie = []
    for i in range(0, marime_populatie, 2):
        p1 = parinti[i]
        p2 = parinti[i+1]
        cut = np.random.randint(1, 9)
        c1 = np.concatenate((p1[:cut], p2[cut:]))
        c2 = np.concatenate((p2[:cut], p1[cut:]))
        noua_populatie.extend([c1, c2])
        
    populatie = np.array(noua_populatie)
    mask = np.random.rand(marime_populatie, 10) < rata_mutatie
    populatie = np.where(mask, 1 - populatie, populatie)

print("\nREZULTAT FINAL")
print("Eroare minima:", min_eroare_global)
print("Pachet 1 (Suma):", carti[best_cromozom_global == 0])
print("Pachet 2 (Produs):", carti[best_cromozom_global == 1])