import numpy as np
x1 = 1
x2 = 2
c = 0.01
prag = 0.0000000000000000000001
y =5
wxx = 15
wnx = 18
st =1
while st:
    wxx1 = wxx - c* (y - wxx*x1 -wnx*x2) * (-x1)
    wnx1 = wnx - c* (y - wxx*x1 -wnx*x2) * (-x2)
    if prag >= (wxx-wxx1) and prag >= (wnx - wnx1): st = 0
    wxx = wxx1
    wnx = wnx1
print (f"W1 = {wxx1} // W2 = {wnx1}")