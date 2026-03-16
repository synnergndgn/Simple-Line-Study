import matplotlib.pyplot as plt
import pandas as pd
import matplotlib
import numpy as np
import pandas
import pulp
from pulp import *

problem = LpProblem("MROF_Model",LpMaximize)

a = LpVariable("Product_1",lowBound=0) #S087
b = LpVariable("Product_2",lowBound=0) #S500
c = LpVariable("Product_3",lowBound=0) #S508
d = LpVariable("Product_4",lowBound=0) #S135
e = LpVariable("Product_5",lowBound=0) #S208
f = LpVariable("Product_6",lowBound=0) #S223
g = LpVariable("Product_7",lowBound=0) #S316
h = LpVariable("Product_7",lowBound=0) #S533
i = LpVariable("Product_7",lowBound=0) #S323
j = LpVariable("Product_7",lowBound=0) #S404
k = LpVariable("Product_7",lowBound=0) #S540

problem += (a+b+c+d+e+f+g+h+i+j+k), "Product_Per_Delivery"

problem += (a <= 10),"Product_A_Line_Side_Capacity"
problem += (b <= 10),"Product_B_Line_Side_Capacity"
problem += (c <= 13),"Product_C_Line_Side_Capacity"
problem += (d <= 14),"Product_D_Line_Side_Capacity"
problem += (e <= 13),"Product_E_Line_Side_Capacity"
problem += (f <= 3),"Product_F_Line_Side_Capacity"
problem += (g <= 3),"Product_G_Line_Side_Capacity"
problem += (h <= 12),"Product_H_Line_Side_Capacity"
problem += (j <= 10),"Product_I_Line_Side_Capacity"
problem += (i <= 26),"Product_J_Line_Side_Capacity"
problem += (k <= 13),"Product_K_Line_Side_Capacity"

problem += (a*0.93 == b*2.09)
problem += (a*0.56 == c*2.09)
problem += (a*11.50 == d*2.09)
problem += (a*11.50 == e*2.09)
problem += (a*1.44 == f*2.09)
problem += (a*1.44 == g*2.09)
problem += (a*4.67 == h*2.09)
problem += (a*11.50 == i*2.09)
problem += (a*11.50 == j*2.09)
problem += (a*4.67 == k*2.09)

# scale = LpVariable("scale", lowBound=0)
#
# problem += a == 2.09 * scale
# problem += b == 0.93 * scale
# problem += c == 0.56 * scale
# problem += d == 11.50 * scale
# problem += e == 11.50 * scale
# problem += f == 1.44 * scale
# problem += g == 1.44 * scale
# problem += h == 4.67 * scale
# problem += i == 11.50 * scale
# problem += j == 11.50 * scale
# problem += k == 4.67 * scale

problem += (((a*0.39 + b*0.39 + c*0.39 + d*0.39 + e*0.39 + f*0.39 + g*0.39 + h*0.43 + i*0.43 + j*0.43 + k*0.43) <= 3)
            ,"CL")

status = problem.solve()

solved_a = round(value(a),1)
solved_b = round(value(b),1)
solved_c = round(value(c),1)
solved_d = round(value(d),1)
solved_e = round(value(e),1)
solved_f = round(value(f),1)
solved_g = round(value(g),1)
solved_h = round(value(h),1)
solved_i = round(value(i),1)
solved_j = round(value(j),1)
solved_k = round(value(k),1)

print(f"Status: {LpStatus[status]}")
print(f"Product 1: {solved_a}")
print(f"Product 2: {solved_b}")
print(f"Product 3: {solved_c}")
print(f"Product 4: {solved_d}")
print(f"Product 5: {solved_e}")
print(f"Product 6: {solved_f}")
print(f"Product 7: {solved_g}")
print(f"Product 8: {solved_h}")
print(f"Product 9: {solved_i}")
print(f"Product 10: {solved_j}")
print(f"Product 11: {solved_k}")

print(f"Total box per cycle: {solved_a+solved_b+solved_c+solved_d+solved_e
                              +solved_f+solved_g+solved_h+solved_i+solved_j+solved_k}")
print(f"Total box requirement per day: {61.79}")
cycle_count = round(61.79)/round(solved_a+solved_b+solved_c+solved_d+solved_e+
                                 solved_f+solved_g+solved_h+solved_i+solved_j+solved_k)
print(f"Cycle count per day: {cycle_count}")
print(f"Volume per cycle: {a*0.39 + b*0.39 + c*0.39 + d*0.39 + e*0.39 
                           + f*0.39 + g*0.39 + h*0.43 + i*0.43 + j*0.43 + k*0.43}")
print(f"MROF: {854/round(cycle_count)}")

for name,i in problem.constraints.items():
    print(f"{name}: slack= {i.slack:.2f}, shadow price = {i.pi:.2f}")

