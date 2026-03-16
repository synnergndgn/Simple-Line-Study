import matplotlib.pyplot as plt
import pandas as pd
import pulp
import matplotlib
import numpy as np
import pandas
from pulp import *

problem = LpProblem("MROF_Model",LpMaximize)

a = LpVariable("Product_1",lowBound=0) #S569
b = LpVariable("Product_2",lowBound=0) #S513
c = LpVariable("Product_3",lowBound=0) #S384
d = LpVariable("Product_4",lowBound=0) #S506
e = LpVariable("Product_5",lowBound=0) #S512
f = LpVariable("Product_6",lowBound=0) #S538

problem += (a+b+c+d+e+f), "Product_Per_Delivery"

problem += (a <= 15), "Product_A_Line_Side_Capacity"
problem += (b <= 13), "Product_B_Line_Side_Capacity"
problem += (c <= 13), "Product_C_Line_Side_Capacity"
problem += (d <= 12), "Product_D_Line_Side_Capacity"
problem += (e <= 13), "Product_E_Line_Side_Capacity"
problem += (f <= 10), "Product_F_Line_Side_Capacity"

problem += (a*2.15 == b*11.21)
problem += (a*9.58 == c*11.21)
problem += (a*3.89 == d*11.21)
problem += (a*3.89 == e*11.21)
problem += (a*1.77 == f*11.21)
problem += (c*1.77 == f*9.58)
problem += (b*3.89 == e*2.15)

problem += (a*0.33+b*0.33+c*0.33+d*0.13+e*0.13+f*0.13 <= 1)

status = problem.solve()

solved_a = round(value(a),1)
solved_b = round(value(b),1)
solved_c = round(value(c),1)
solved_d = round(value(d),1)
solved_e = round(value(e),1)
solved_f = round(value(f),1)

print(f"Status: {LpStatus[status]}")
print(f"Product 1: {solved_a}")
print(f"Product 2: {solved_b}")
print(f"Product 3: {solved_c}")
print(f"Product 4: {solved_d}")
print(f"Product 5: {solved_e}")
print(f"Product 6: {solved_f}")

print(f"Total box per cycle: {solved_a+solved_b+solved_c+solved_d+solved_e+solved_f}")
print(f"Total box requirement per day: {32.49}")
cycle_count = round(32.49)/round(solved_a+solved_b+solved_c+solved_d+solved_e+solved_f)
print(f"Cycle count per day: {cycle_count}")
print(f"Volume per cycle: {0.33*value(a)+0.33*value(b)+0.33*value(c)+
                           0.13*value(d)+0.13*value(e)+0.13*value(f)}")
print(f"MROF: {854/cycle_count}")

for name,i in problem.constraints.items():
    print(f"{name}: slack= {i.slack:.2f}, shadow price = {i.pi:.2f}")