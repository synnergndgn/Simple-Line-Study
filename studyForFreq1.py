import matplotlib.pyplot as plt
import pandas as pd
import pulp
import matplotlib
import numpy as np
import pandas
from pulp import *

problem = LpProblem("MROF_Model",LpMaximize)

a = LpVariable("Product_1",lowBound=0) #S168
b = LpVariable("Product_2",lowBound=0) #S647

problem += (a+b), "Product_Per_Delivery"

problem += (a <= 14), "Product_A_Line_Side_Capacity"
problem += (b <= 7), "Product_B_Line_Side_Capacity"

problem +=(a*2.3 == b*1.15), "AB"

problem += (a*0.05 + b*0.05 <=1), "Carry Limit"

status = problem.solve()

solved_a = round(value(a),2)
solved_b = round(value(b),2)

print(f"Status: {LpStatus[status]}")
print(f"Product 1: {solved_a}")
print(f"Product 2: {solved_b}")

print(f"Total box per cycle: {solved_a+solved_b}")
print(f"Total box requirement per day: {3.45}")
cycle_count = 3.45/(solved_a+solved_b)
print(f"Cycle count per day: {cycle_count}")
print(f"Volume per cycle: {0.05*value(a)+0.05*value(b)}")
print(f"MROF: {854/cycle_count}")
for name,i in problem.constraints.items():
    print(f"{name}: slack= {i.slack:.2f}, shadow price = {i.pi:.2f}")