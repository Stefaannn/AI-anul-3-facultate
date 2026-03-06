import numpy as np
from numpy.linalg import norm

def produs_scalar (vector1, vector2):
    prodscal = np.dot(vector1, vector2)
    return prodscal

def lungime_vector (vector1):
    lungime = np.linalg.norm(vector1)
    return lungime

def cosinus(vector1, vector2):
    ps = produs_scalar(vector1, vector2)
    norm_vector1 = norm(vector1)
    norm_vector2 = norm(vector2)
    
    if (norm_vector1 * norm_vector2) == 0:
        return 0  # evit impartirea la 0.
    else:
        return ps / (norm_vector1 * norm_vector2)

x = np.array([2, 1, 2])
y = np.array([1,-1,4])

cos = cosinus(x, y)
print(f"Cosinusul unghiului dintre cei 2 vectori este: {cos}")
lungime_x = lungime_vector(x)
lungime_y = lungime_vector(y)
print (f"Lungimea vectorului x este:  {lungime_x}")
print (f"Lungimea vectorului y este:  {lungime_y}")
prod = produs_scalar(x,y)
print (f"Produsul scalar dintre cei 2 vectori este: {prod}")