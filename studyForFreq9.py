import matplotlib.pyplot as plt
import pandas as pd
import pulp
import matplotlib
import numpy as np
import pandas
from pulp import *

problem = LpProblem("MROF_Model",LpMaximize)

a = LpVariable("Product_1",lowBound=0) #U135

problem += (a)
problem += (a <= 21), "Product_A_Line_Side_Capacity"
problem += (a*0.61 <=7), "Carry_Limit"

status = problem.solve()

solved_a = round(value(a),1)
print(f"Status: {LpStatus[status]}")
print(f"Product 1: {solved_a}")
print(f"Total box per cycle: {solved_a}")
print(f"Total box requirement per day: {106.88}")
cycle_count = round(106.88)/round(solved_a)
print(f"Cycle count per day: {cycle_count}")
print(f"Volume per cycle: {0.61*value(a)}")
print(f"MROF: {854/round(cycle_count)}")
for name,i in problem.constraints.items():
    print(f"{name}: slack= {i.slack:.2f}, shadow price = {i.pi:.2f}")

study = pd.read_excel("uprb1study_9.xlsx")
studyDf = pd.DataFrame(study)

plt.plot(studyDf["Dolly_Count"],studyDf["Box_Per_Cycle"],linestyle=":",color="purple")
plt.xlabel("Dolly Count")
plt.ylabel("Box Per Cycle")
plt.grid()

# plt.scatter(studyDf["Dolly_Count"],studyDf["Cycle_Count"],color="red",label="Cycle/Dolly")
# plt.scatter(studyDf["Dolly_Count"],studyDf["MROF"],color="green",label="MROF/Dolly")
# plt.scatter(studyDf["Dolly_Count"],studyDf["Box_Per_Cycle"],color="purple",label="Box/Dolly")
# plt.xlabel("Dolly Count")
# plt.legend()

plt.show()