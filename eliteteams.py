import pandas as pd
import seaborn as sns
#import duckdb
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Georgia"] + plt.rcParams["font.serif"]
plt.rcParams["axes.titleweight"] = "bold"
plt.rcParams["figure.titleweight"] = "bold"

champions = pd.read_csv("/Users/ShivaniAnand/Downloads/champions.csv")
#print(champions.head())

distinctTeams = set(champions.values.ravel())
distinctTeams = list(distinctTeams)

#FREQUENCY
champCount = pd.DataFrame(index = np.arange(len(distinctTeams)), columns = ['Club', 'Appearances'])
champCount['Club'] = distinctTeams
#print(champCount)

for i in range(len(distinctTeams)):
    champCount.at[i, 'Appearances'] = champions.isin([champCount["Club"].at[i]]).sum().sum()

#print(champCount)

plt.scatter(champCount['Club'], champCount['Appearances'])
plt.xticks(ticks = champCount['Club'][champCount['Appearances'] > 2])

eliteFreq = [distinctTeams[i] for i in range(len(distinctTeams)) if champCount['Appearances'][i] > 2]
#print(eliteFreq)

for i in range(len(eliteFreq)):
    plt.vlines(x = eliteFreq[i], ymin = 0, ymax = champCount.loc[champCount['Club'] == eliteFreq[i], 'Appearances'], colors = 'red', linestyles = '--')

plt.xticks(rotation = 90)
plt.title('Frequency of Appearance in the UEFA Champions League Round of 16 (2021-2025)')
plt.xlabel('Club')
plt.ylabel('Number of Appearances\n2021-2025')
plt.tight_layout() 
plt.show()

#CONSISTENCY
champConsec = pd.DataFrame(index = np.arange(len(distinctTeams)), columns = ['Club', 'Max Appearance Streak'])
champConsec['Club'] = distinctTeams

#print(champConsec)

for i in range(len(distinctTeams)):
    hasTarget = champions.eq(distinctTeams[i]).any()
    maxConsecCols = hasTarget.groupby((~hasTarget).cumsum()).sum().max()
    champConsec.at[i, 'Max Appearance Streak'] = maxConsecCols

print(champConsec)

plt.scatter(champConsec['Club'], champConsec['Max Appearance Streak'])
plt.xticks(ticks = champConsec['Club'][champConsec['Max Appearance Streak'] > 2])

eliteConsec = [distinctTeams[i] for i in range(len(distinctTeams)) if champConsec['Max Appearance Streak'][i] > 2]
#print(eliteConsec)

for i in range(len(eliteConsec)):
    plt.vlines(x = eliteConsec[i], ymin = 0, ymax = champConsec.loc[champConsec['Club'] == eliteConsec[i], 'Max Appearance Streak'], colors = 'red', linestyles = '--')

plt.xticks(rotation = 90)
plt.title('Longest Consecutive Appearance Streak in the UEFA Champions League Round of 16 (2021-2025)')
plt.xlabel('Club')
plt.ylabel('Longest Consecutive Appearance Streak\n2021-2025')
plt.tight_layout() 
plt.show()


#OVERALL ELITES BY CHAMPIONS
champOverall = pd.concat([champCount, champConsec.drop(columns = ['Club'])], axis = 1)
#print(champOverall)

eliteChamps = pd.Index(eliteFreq).intersection(eliteConsec).tolist()
print(eliteChamps)

#FILTERING CHAMPIONS ELITES FURTHER BY DOMESTIC CHAMPIONSHIPS
domesticSuccess = pd.read_csv("/Users/ShivaniAnand/Downloads/domesticsuccess.csv")
#print(domesticSuccess.head())

elites = eliteChamps

for i in range(len(domesticSuccess)):
    if domesticSuccess['Won Domestic League At Least Once in Past 5 Years?'][i] == False:
        elites.remove(domesticSuccess['Club'][i])

print(elites)
