import csv
import numpy as np

myList = []
calea_fisier = 'C:/Users/solze/Desktop/iris.data'
with open(calea_fisier) as csvfile:
    readCSV = csv.reader(csvfile, delimiter=',')
    for row in readCSV:
        if len(row) == 5:
            myList.append([float(row[0]), float(row[1]), float(row[2]), float(row[3])])

npArray = np.array(myList)
normalizedArray = npArray.copy()
for i in range(npArray.shape[1]):
    coloana = npArray[:, i]
    val_min = coloana.min()
    val_max = coloana.max()
    normalizedArray[:, i] = (coloana - val_min) / (val_max - val_min)

print("\nPrimele 5 randuri ale setului de date normalizat este: ")
for row in normalizedArray[:5]:
    print(np.round(row, 4))

