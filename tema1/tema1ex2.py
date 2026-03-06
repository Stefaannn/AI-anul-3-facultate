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
mmmmArray = npArray.copy()
for i in range(npArray.shape[1]):
    coloana = npArray[:, i]
    val_min = coloana.min()
    val_max = coloana.max()
    mediana = np.median(coloana)
    media_coloanei = np.mean(coloana)
    mmmmArray[i, 0] = val_min
    mmmmArray[i, 1] = val_max
    mmmmArray[i, 2] = mediana
    mmmmArray[i, 3] = media_coloanei
print("\nValorile prelucrate sunt: ")
for row in mmmmArray[:4]:
    print(np.round(row, 4))