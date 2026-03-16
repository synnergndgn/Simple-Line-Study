import matplotlib.pyplot as plt
import pandas as pd
import pulp
import matplotlib
import numpy as np
import pandas
from pulp import *

problem = LpProblem("MROF_Model",LpMaximize)

a = LpVariable("Product_1",lowBound=0) #S130
b = LpVariable("Product_2",lowBound=0) #U071
c = LpVariable("Product_3",lowBound=0) #U072


problem += (a+b+c), "Product_Per_Delivery"

problem += (a <= 8), "Product_A_Line_Side_Capacity"
problem += (b <= 14), "Product_B_Line_Side_Capacity"
problem += (c <= 14), "Product_C_Line_Side_Capacity"

problem += (31.94*c == 25.74*a), "AC"
problem += (25.74*c == 25.74*b), "BC"

problem += ((0.73*a+0.73*b+0.73*c) <=1), "Carry_Limit"

status = problem.solve()

solved_a = round(value(a),1)
solved_b = round(value(b),1)
solved_c = round(value(c),1)

print(f"Status: {LpStatus[status]}")
print(f"Product 1: {solved_a}")
print(f"Product 2: {solved_b}")
print(f"Product 3: {solved_c}")

print(f"Total box per cycle: {solved_a+solved_b+solved_c}")
print(f"Total box requirement per day: {83.42}")
cycle_count = round(83.42)/round(solved_a+solved_b+solved_c)
print(f"Cycle count per day: {cycle_count}")
print(f"Volume per cycle: {0.73*value(a)+0.73*value(b)+0.73*value(c)}")
print(f"MROF: {854/round(cycle_count)}")

for name,i in problem.constraints.items():
    print(f"{name}: slack= {i.slack:.2f}, shadow price = {i.pi:.2f}")