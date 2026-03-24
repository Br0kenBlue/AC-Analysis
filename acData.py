import sqlite3

conn = sqlite3.connect('ac.db')

Name = input("Product name: ")
Rating = int(input("Rating: "))
Cost = int(input("Cost: "))
Power = int(input("Power: "))

PowerPM = Power*8*30/1000
PowerCostPM = PowerPM*5
FiveYear = PowerCostPM*4*5

records = [Name, Rating, Cost, Power, PowerPM, PowerCostPM, FiveYear]

conn.execute("INSERT INTO analysis (Name, Rating, Cost, Power, PowerPM, PowerCostPM, FiveYear) VALUES (?,?,?,?,?,?,?)", records)
conn.commit()
conn.close()