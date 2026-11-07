import pandas as pd
import seaborn as sns
#import duckdb
import matplotlib.pyplot as plt
import numpy as np

champions = pd.read_csv("/Users/ShivaniAnand/Downloads/champions.csv")
#print(champions.head())

#champions = champions.astype("string")
#print(champions.isin(['Manchester City F.C.']).sum().sum())

distinctTeams = set(champions.values.ravel())
distinctTeams =  list(distinctTeams)

champCount = pd.DataFrame(index = np.arange(len(distinctTeams)), columns = ['Club', 'Appearances'])
champCount['Club'] = distinctTeams
print(champCount)

for i in range(len(distinctTeams)):
    champCount.at[i, 'Appearances'] = champions.isin([champCount["Club"].at[i]]).sum().sum()

print(champCount)

plt.scatter(champCount['Club'], champCount['Appearances'])
plt.xticks(ticks = champCount['Club'][champCount['Appearances'] > 2])

plt.xticks(rotation = 45)
plt.tight_layout() 
plt.show()

