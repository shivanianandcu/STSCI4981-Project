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

forwards = eliteStats.loc[eliteStats['Position'] == 'Forward'].copy()
mids = eliteStats.loc[eliteStats['Position'] == 'Midfielder'].copy()
defs = eliteStats.loc[eliteStats['Position'] == 'Defender'].copy()
gks = eliteStats.loc[eliteStats['Position'] == 'Goalkeeper'].copy()

#CONVERTING CERTAIN STATS TO PER-90 FIGURES AND CALCULATING Z SCORES TO STANDARDIZE STATS
eliteStats['Minutes (Total, Previous Year)'] = eliteStats['Minutes (Total, Previous Year)'].str.replace(',', '', regex = False)
eliteStats['Minutes (Total, Previous Year)'] = eliteStats['Minutes (Total, Previous Year)'].astype(float)

eliteStats['Saves / 90'] = (eliteStats['Saves'] / eliteStats['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
eliteStats['Tackles Won / 90'] = (eliteStats['Tackles Won'] / eliteStats['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
eliteStats['Final-Third Wins / 90'] = (eliteStats['Possession Won in Final Third'] / eliteStats['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
eliteStats['Blocked Shots / 90'] = (eliteStats['Blocked Shots'] / eliteStats['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
eliteStats['Penalties / 90'] = (eliteStats['Penalties'] / eliteStats['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
eliteStats['Goals / 90'] = (eliteStats['Goals'] / eliteStats['Minutes (Total, Previous Year)'].replace(0, np.nan))*90

eliteStats['Pass Completion'] = eliteStats['Pass Completion'].str.replace('%', '', regex = False)
eliteStats['Pass Completion'] = eliteStats['Pass Completion'].astype(float)
eliteStats['zPass'] = (eliteStats['Pass Completion'] - eliteStats['Pass Completion'].mean()) / eliteStats['Pass Completion'].std()
eliteStats['zSaves'] = (eliteStats['Saves / 90'] - eliteStats['Saves / 90'].mean()) / eliteStats['Saves / 90'].std()
eliteStats['zTackles'] = (eliteStats['Tackles Won / 90'] - eliteStats['Tackles Won / 90'].mean()) / eliteStats['Tackles Won / 90'].std()
eliteStats['zFT'] = (eliteStats['Final-Third Wins / 90'] - eliteStats['Final-Third Wins / 90'].mean()) / eliteStats['Final-Third Wins / 90'].std()
eliteStats['zBS'] = (eliteStats['Blocked Shots / 90'] - eliteStats['Blocked Shots / 90'].mean()) / eliteStats['Blocked Shots / 90'].std()
eliteStats['zGoals'] = (eliteStats['Goals / 90'] - eliteStats['Goals / 90'].mean()) / eliteStats['Goals / 90'].std()
eliteStats['Shooting Accuracy'] = eliteStats['Shooting Accuracy'].str.replace('%', '', regex = False)
eliteStats['Shooting Accuracy'] = eliteStats['Shooting Accuracy'].astype(float)
eliteStats['zSA'] = (eliteStats['Shooting Accuracy'] - eliteStats['Shooting Accuracy'].mean()) / eliteStats['Shooting Accuracy'].std()
eliteStats['zPens'] = (eliteStats['Penalties / 90'] - eliteStats['Penalties / 90'].mean()) / eliteStats['Penalties / 90'].std()


#HEAT MAP FOR AVERAGE GK STATS PER CLUB
#Text matrix - raw (per-90) data
gks['Pass Completion'] = gks['Pass Completion'].str.replace('%', '', regex = False)
gks['Pass Completion'] = gks['Pass Completion'].astype(float)
aveClubGkPass = [None] * 7
for i in range(len(aveClubGkPass)):
    aveClubGkPass[i] = (gks.loc[gks['Club'] == elites[i], 'Pass Completion']).mean()

gks['Minutes (Total, Previous Year)'] = gks['Minutes (Total, Previous Year)'].str.replace(',', '', regex = False)
gks['Minutes (Total, Previous Year)'] = gks['Minutes (Total, Previous Year)'].astype(float)
gks['Saves / 90'] = (gks['Saves'] / gks['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
aveClubGkSaves = [None] * 7
for i in range(len(aveClubGkSaves)):
    aveClubGkSaves[i] = (gks.loc[gks['Club'] == elites[i], 'Saves / 90']).mean()

gkAves = np.array([
    aveClubGkPass,
    aveClubGkSaves
])

#Color matrix - z scores
gkZPass = (aveClubGkPass - eliteStats['Pass Completion'].mean()) / eliteStats['Pass Completion'].std()
gkZSaves = (aveClubGkSaves - eliteStats['Saves / 90'].mean()) / eliteStats['Saves / 90'].std()

gkZ = np.array([
    gkZPass,
    gkZSaves
])

#Heat map
rows = ['Pass completion (%)', 'Saves / 90']
cols = elites

fig, ax = plt.subplots()
im = ax.imshow(gkZ, cmap="YlOrRd")

cbar = ax.figure.colorbar(im, ax=ax)
cbar.ax.set_ylabel("z-score", rotation=-90, va="bottom")

ax.set_xticks(np.arange(len(cols)), labels=cols)
ax.set_yticks(np.arange(len(rows)), labels=rows)

for i in range(len(rows)):
    for j in range(len(cols)):
        ax.text(j, i, f"{gkAves[i, j]:.2f}", ha="center", va="center", color="black")

ax.set_title("Average Signing by Club - Goalkeeper, All Years")
plt.xticks(rotation = 90)
fig.tight_layout()
plt.show()


#DEFENDERS