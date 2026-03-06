import numpy as np
date_instruire = np.array([
    [45, 85],
    [50, 43],
    [40, 80],
    [55, 42],
    [200, 43],
    [48, 40],
    [195, 41],
    [43, 87], 
    [190, 40]  
])

nr_prototipuri = 3
nr_epoci = 100
c = 0.5 
np.random.seed(42)
prototipuri = np.random.rand(nr_prototipuri, 2) * 200

print("Prototipuri initiale (aleatoare)")
print(prototipuri)
print("\nIncepe instruirea")
for epoca in range(nr_epoci):
    for pattern in date_instruire:
        distante = []
        for prototip in prototipuri:
            d = np.linalg.norm(pattern - prototip)
            distante.append(d)
        index_castigator = np.argmin(distante)
        prototipul_vechi = prototipuri[index_castigator]
        diferenta = pattern - prototipul_vechi
        
        prototipuri[index_castigator] = prototipul_vechi + c * diferenta

print("Instruirea s-a terminat!")
print("\nPrototipuri Finale (Centrele grupurilor)")
print(prototipuri)

print("\n Clasificarea obiectelor pe baza prototipurilor invatate")

grupuri = {0: [], 1: [], 2: []}

for pattern in date_instruire:
    distante = []
    for prototip in prototipuri:
        distante.append(np.linalg.norm(pattern - prototip))
    
    index_castigator = np.argmin(distante)
    grupuri[index_castigator].append(pattern)

nume_posibile = ["Grup A", "Grup B", "Grup C"] 

for i in range(nr_prototipuri):
    print(f"\nPrototipul {i+1} (Coordonate: {np.round(prototipuri[i], 1)}):")
    if len(grupuri[i]) == 0:
        print("  (Niciun obiect asignat)")
    else:
        for obiect in grupuri[i]:
            print(f"  Obiect dimensiuni: {obiect}")
            latime, inaltime = obiect
            tip = "Necunoscut"
            if latime > 150: tip = "Pat (Latime mare)"
            elif inaltime > 70: tip = "Scaun (Inalt)"
            else: tip = "Masa (Mica/Patrata)"
            print(f" pare a fi: {tip}")