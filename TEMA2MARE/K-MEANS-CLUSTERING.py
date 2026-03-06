import numpy as np

puncte = np.array([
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
K = 3
indici_aleatori = np.random.choice(len(puncte), K, replace=False)
centroizi = puncte[indici_aleatori].copy() 

print("Centroizi initiali (alesi aleator din puncte)")
print(centroizi)
centroizii_schimbat = True
numar_iteratie = 0
while centroizii_schimbat:
    numar_iteratie += 1
    clustere = {0: [], 1: [], 2: []}
    
    for p in puncte:
        distante = []
        for c in centroizi:
            d = np.linalg.norm(p - c)
            distante.append(d)
        index_castigator = np.argmin(distante)
        clustere[index_castigator].append(p)
    centroizi_noi = []
    
    for i in range(K):
        puncte_in_cluster = np.array(clustere[i])
        
        if len(puncte_in_cluster) > 0:
            noul_c = np.mean(puncte_in_cluster, axis=0)
        else:
            noul_c = centroizi[i]
            
        centroizi_noi.append(noul_c)
    
    centroizi_noi = np.array(centroizi_noi)
    if np.allclose(centroizi, centroizi_noi):
        centroizii_schimbat = False
        print(f"\n Convergenta atinsa dupa {numar_iteratie} iteratii.")
    else:
        centroizi = centroizi_noi
print("\nREZULTATE FINALE K-MEANS")

for i in range(K):
    print(f"\nCLUSTER {i+1}")
    print(f"Centroid Final: {np.round(centroizi[i], 2)}")
    print("Puncte asociate:")
    
    grup = np.array(clustere[i])
    if len(grup) > 0:
        for p in grup:
            print(f"  [{p[0]}, {p[1]}]")
    else:
        print("(Cluster gol)")