import numpy as np

def clasificator (vector1, vector2):
    prod = np.dot(vector1, vector2)
    if prod > 0:
         print (f"Punctul cu coordonatele {vector1} are sgn pozitiv")
    else: print (f"Punctul cu coordonatele {vector1} are sgn negativ")

p0 = np.array([-1, -1, -1])
p1 = np.array([-1, -1, 1])
p2 = np.array([-1, 1, -1])
p3 = np.array([-1, 1, 1])
p4 = np.array([1, -1, -1])
p5 = np.array([1, -1, 1])
p6 = np.array([1, 1, -1])
p7 = np.array ([1, 1, 1])
unitate = np.array([1, 1, 1])
clasificator (p0, unitate)
clasificator (p1, unitate)
clasificator (p2, unitate)
clasificator (p3, unitate)
clasificator (p4, unitate)
clasificator (p5, unitate)
clasificator (p6, unitate)
clasificator (p7, unitate)
