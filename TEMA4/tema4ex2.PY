import numpy as np

def functie_activare (net):
    if net >= 0:
        return 1
    else:
        return -1
    # PENTRU b) INLOCUIM ACEST IF CU URMATOAREA FUNCTIE 
    # return np.tanh(net)  
w = np.array([1, -1]).reshape(2,1)
eta = 1.0
intrari = [
    np.array([1, -2]).reshape(2,1),  #x1
    np.array([0, 1]).reshape(2,1),  #x2
    np.array([2, 3]).reshape(2,1),  #x3
    np.array([1, -1]).reshape(2,1)  #x4
]

print ("START INVATARE")
print (f"Ponderi initiale (w1): {w.T}")
print (f"Rata de invatare (eta): {eta}\n")

w_curent = w.copy()
for i, x in enumerate(intrari):
    pas = i + 1
    print(f"PASUL {pas} (Intrarea x{pas})")
    print(f"Ponderi curente (w{pas}): {w_curent.T}")
    print(f"Intrare (x{pas}):         {x.T}")
    net = np.dot(w_curent.T, x)[0][0]
    print (f"Net (w.T * x): {net:.4f}")
    y = functie_activare(net)
    print (f"Iesire (y= sgn(net)): {y}")
    # PENTRU b) avem: 
    # print (f"Iesire (y= tanh(net)): {y:.4f})
    delta_w = eta * y * x
    print (f"Modificare (delta_w): {delta_w.T}")
    w_curent = w_curent + delta_w
    print (f"Ponderi noi (w{pas+1}):    {w_curent.T}\n")

print (f"Final instruire")
print (f"Ponderile finale (w4) sunt: {w_curent.T}")