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
ponderi = np.array([0.1, 0.8, -1.1, 0.6])
suma_ponderata = (npArray * ponderi).sum(axis=1)
print(suma_ponderata)