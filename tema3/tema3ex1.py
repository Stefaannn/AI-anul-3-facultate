import numpy as np
c = 0.01
x0 = 8
prag = 0.00001
xn = x0
st = 1
while st==1:
    xn1 = xn - c*(6*xn - 6)
    if prag < abs(xn-xn1): st = 0
    xn = xn1
print (f"Minimul local este: {xn1}")    