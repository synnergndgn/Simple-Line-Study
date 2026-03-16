import matplotlib.pyplot as plt
import pandas as pd
import pulp
import matplotlib
import numpy as np
import pandas
from pulp import *

problem = LpProblem("MROF_Model",LpMaximize)

a = LpVariable("Product_1",lowBound=0) #U211
b = LpVariable("Product_2",lowBound=0) #U334
c = LpVariable("Product_3",lowBound=0) #U525
d = LpVariable("Product_4",lowBound=0) #U530


problem += (a+b+c+d), "Product_Per_Delivery"

problem += (a <= 7), "Product_A_Line_Side_Capacity"
problem += (b <= 7), "Product_B_Line_Side_Capacity"
problem += (c <= 6), "Product_C_Line_Side_Capacity"
problem += (d <= 7), "Product_D_Line_Side_Capacity"


problem += (35.93*c == 11.67*a), "AC"
problem += (35.93*c == 11.67*b), "BC"
problem += (11.67*c == 11.67*d), "DC"

problem += (35.93*a == 35.93*b), "AB"
problem += (11.67*a == 35.93*d), "AD"


problem += (11.67*b == 35.93*d), "BD"


problem += ((0.42*a+0.42*b+0.42*c+0.42*d) <=7), "Carry_Limit"


status = problem.solve()

solved_a = round(value(a),1)
solved_b = round(value(b),1)
solved_c = round(value(c),1)
solved_d = round(value(d),1)


print(f"Status: {LpStatus[status]}")
print(f"Product 1: {solved_a}")
print(f"Product 2: {solved_b}")
print(f"Product 3: {solved_c}")
print(f"Product 4: {solved_d}")

print(f"Total box per cycle: {solved_a+solved_b+solved_c+solved_d}")
print(f"Total box requirement per day: {95.20}")
cycle_count = round(95.20)/round(solved_a+solved_b+solved_c+solved_d)
print(f"Cycle count per day: {cycle_count}")
print(f"Volume per cycle: {0.42*value(a)+0.42*value(b)+0.42*value(c)+
                           0.42*value(d)}")
print(f"MROF: {854/round(cycle_count)}")
summm = 0
a = 0
for name,i in problem.constraints.items():
    print(f"{name}: slack= {i.slack:.2f}, shadow price = {i.pi:.2f}")
    if a < 4:
        summm += i.slack
        a += 1
print(summm)