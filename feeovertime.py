import pandas as pd
import seaborn as sns
#import duckdb
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import numpy as np
import statistics

plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Georgia"] + plt.rcParams["font.serif"]
plt.rcParams["axes.titleweight"] = "bold"
plt.rcParams["figure.titleweight"] = "bold"

eliteStats = pd.read_csv("/Users/ShivaniAnand/Downloads/eliteStatsUSDFinalREAL.csv")
eliteStats = eliteStats.rename(columns = {'Position (Primary)': 'Position'})

elites = ['Arsenal', 'Barcelona', 'Bayern Munich', 'Inter Milan', 'Manchester City', 'Paris Saint-Germain', 'Real Madrid']
years = [2022, 2023, 2024, 2025, 2026]

#All clubs: Fees vs Year
plt.scatter(eliteStats['Year of Transfer'], eliteStats['Transfer Fee'])
plt.scatter(
    years,
    [np.median(eliteStats['Transfer Fee'][eliteStats['Year of Transfer'] == val]) for val in years],
    color='red',
    marker='_',
    s=200,  
    linewidths=3,
    zorder=3, 
    label='Median Fee',
)

unique_x, inverse_indices = np.unique(eliteStats['Year of Transfer'], return_inverse=True)
meanFees = np.bincount(inverse_indices, weights= eliteStats['Transfer Fee']) / np.bincount(inverse_indices)
plt.scatter(
    unique_x,
    meanFees,
    color='yellow',
    marker='D',
    s=30,
    linewidths=3,
    zorder=3,
    label='Mean Fee',
)

plt.title('Transfer Fees, 2022-2026, All Clubs')
plt.xlabel('Year of Transfer')
plt.ylabel('Transfer Fee (millions of USD)')
plt.ylim(top = max(eliteStats['Transfer Fee']))
plt.legend()
plt.gca().xaxis.set_major_locator(MaxNLocator(integer=True))
plt.show()


#Barcelona: Fees vs Year
barcelona = eliteStats.loc[eliteStats['Club'] == 'Barcelona']

plt.scatter(barcelona['Year of Transfer'], barcelona['Transfer Fee'], color = 'purple')
plt.scatter(
    years,
    [np.median(barcelona['Transfer Fee'][barcelona['Year of Transfer'] == val]) for val in years],
    color='green',
    marker='_',
    s=200,  
    linewidths=3,
    zorder=3, 
    label='Median Fee',
)

unique_x, inverse_indices = np.unique(barcelona['Year of Transfer'], return_inverse=True)
meanFees = np.bincount(inverse_indices, weights= barcelona['Transfer Fee']) / np.bincount(inverse_indices)
plt.scatter(
    unique_x,
    meanFees,
    color='yellow',
    marker='D',
    s=30,
    linewidths=3,
    zorder=3,
    label='Mean Fee',
)

plt.title('Barcelona Transfer Fees, 2022-2026')
plt.xlabel('Year of Transfer')
plt.ylabel('Transfer Fee (millions of USD)')
plt.ylim(top = max(eliteStats['Transfer Fee']))
plt.legend()
plt.gca().xaxis.set_major_locator(MaxNLocator(integer=True))
plt.show()


#Inter Milan: Fee vs Year
inter = eliteStats.loc[eliteStats['Club'] == 'Inter Milan']

plt.scatter(inter['Year of Transfer'], inter['Transfer Fee'], color = 'purple')
plt.scatter(
    years,
    [np.median(inter['Transfer Fee'][inter['Year of Transfer'] == val]) for val in years],
    color='green',
    marker='_',
    s=200,  
    linewidths=3,
    zorder=3, 
    label='Median Fee',
)

unique_x, inverse_indices = np.unique(inter['Year of Transfer'], return_inverse=True)
meanFees = np.bincount(inverse_indices, weights= inter['Transfer Fee']) / np.bincount(inverse_indices)
plt.scatter(
    unique_x,
    meanFees,
    color='yellow',
    marker='D',
    s=30,
    linewidths=3,
    zorder=3,
    label='Mean Fee',
)

plt.title('Inter Milan Transfer Fees, 2022-2026')
plt.xlabel('Year of Transfer')
plt.ylabel('Transfer Fee (millions of USD)')
plt.ylim(top = max(eliteStats['Transfer Fee']))
plt.legend()
plt.gca().xaxis.set_major_locator(MaxNLocator(integer=True))
plt.show()