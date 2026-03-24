import sqlite3
import matplotlib.pyplot as plt
import numpy as np
# ID, Name, Rating, Cost, Power, PowerPM, PowerCostPM, FiveYear
conn = sqlite3.connect('ac.db')

name = []
powercost = []

list = conn.execute("Select * FROM analysis")
for row in list:
    name.append(row[1])    
    powercost.append(row[6])

conn.close()

x = np.array(name)
y = np.array(powercost)

plt.bar(x,y)
plt.xlabel("Product Name")
plt.ylabel("Average cost power per month")
plt.show()