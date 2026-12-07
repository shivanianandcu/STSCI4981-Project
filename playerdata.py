import pandas as pd
import seaborn as sns
#import duckdb
import matplotlib.pyplot as plt
import numpy as np

eliteStats = pd.read_csv("/Users/ShivaniAnand/Downloads/eliteStatsUSDFinalREAL.csv")
eliteStats = eliteStats.rename(columns = {'Position (Primary)': 'Position'})
print(eliteStats.head())

#ALL CLUBS: MEDIAN AND MEAN TRANSFER QUANTITIES BY POSITION BY YEAR
forwards = eliteStats[eliteStats['Position'] == 'Forward']
mids = eliteStats[eliteStats['Position'] == 'Midfielder']
defs = eliteStats[eliteStats['Position'] == 'Defender']
gks = eliteStats[eliteStats['Position'] == 'Goalkeeper']

plt.plot()