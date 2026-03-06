import csv

lista_x = []
lista_y = []

nume_fisier = r"C:\Users\solze\AI\regresie_lin\Salary_Data.csv"

with open(nume_fisier, "r") as fisier:
    cititor = csv.reader(fisier)
    next(cititor) 
    for rand in cititor:
        lista_x.append(float(rand[0]))
        lista_y.append(float(rand[1]))

n = len(lista_x)
w1 = 0.0
w2 = 0.0
c = 0.01 
numar_iteratii = 10000 

for _ in range(numar_iteratii):
    suma_gradient_w1 = 0.0
    suma_gradient_w2 = 0.0

    for i in range(n):
        y_estimat = w1 * lista_x[i] + w2
        diferenta = lista_y[i] - y_estimat
        
        suma_gradient_w1 += diferenta * lista_x[i]
        suma_gradient_w2 += diferenta

    derivata_w1 = -(1/n) * suma_gradient_w1
    derivata_w2 = -(1/n) * suma_gradient_w2

    w1 = w1 - c * derivata_w1
    w2 = w2 - c * derivata_w2

print("Rezultatele finale sunt:")
print("w1 =", w1)
print("w2 =", w2)