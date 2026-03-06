import math
import random

def sigmoid_bipolar(x):
    return (2.0 / (1.0 + math.exp(-x))) - 1.0

def derivata(output):
    return 0.5 * (1.0 - output ** 2)

date_antrenament = [
    [45, 85, 1],
    [50, 43, -1],
    [40, 80, 1],
    [187, 107, -1],
    [55, 42, -1],
    [200, 43, 1],
    [48, 40, -1],
    [195, 41, 1],
    [43, 87, 1],
    [192, 105, -1],
    [190, 40, 1],
    [188, 100, -1]
]

rata_invatare = 0.1
epoci_maxime = 10000
eroare_maxima = 0.01


v = [[random.uniform(-1, 1) for _ in range(3)] for _ in range(3)] 
w = [random.uniform(-1, 1) for _ in range(4)] 

print("Incepem antrenarea...")

for epoca in range(epoci_maxime):
    eroare_totala = 0
    
    for set_date in date_antrenament:
        z1 = set_date[0] / 200.0
        z2 = set_date[1] / 200.0
        z3 = -1 
        tinta = set_date[2]
        
        intrari = [z1, z2, z3] 
        y = []
        for j in range(3):
            net = 0
            for i in range(3):
                net += v[j][i] * intrari[i]
            y.append(sigmoid_bipolar(net))
        y_bias = y + [-1] 
        
        net_o = 0
        for j in range(4):
            net_o += w[j] * y_bias[j]
        o1 = sigmoid_bipolar(net_o)
        delta_o = 0.5 * (tinta - o1) * (1 - o1**2)
        delta_h = []
        for j in range(3):
            err = 0.5 * (1 - y[j]**2) * (delta_o * w[j])
            delta_h.append(err)
        for j in range(4):
            w[j] = w[j] + rata_invatare * delta_o * y_bias[j]
        for j in range(3):
            for i in range(3):
                v[j][i] = v[j][i] + rata_invatare * delta_h[j] * intrari[i]
        eroare_totala += 0.5 * (tinta - o1) ** 2
    if eroare_totala < eroare_maxima:
        print(f"Gata! Am terminat in {epoca} epoci.")
        break

print(f"Eroare finala: {eroare_totala}")
print("-" * 30)
print("Rezultate finale:")
for set_date in date_antrenament:
    z1 = set_date[0] / 200.0
    z2 = set_date[1] / 200.0
    z3 = -1
    intrari = [z1, z2, z3]
    y = []
    for j in range(3):
        net = 0
        for i in range(3):
            net += v[j][i] * intrari[i]
        y.append(sigmoid_bipolar(net))
    
    y_bias = y + [-1]
    
    net_o = 0
    for j in range(4):
        net_o += w[j] * y_bias[j]
    o1 = sigmoid_bipolar(net_o)
    rezultat_text = "Clasa 1" if o1 > 0 else "Clasa -1"
    print(f"Input: {set_date[0]}, {set_date[1]} -> Tinta: {set_date[2]} -> Reteaua zice: {o1:.4f} ({rezultat_text})")