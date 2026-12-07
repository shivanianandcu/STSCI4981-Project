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
gkZPass = (aveClubGkPass - gks['Pass Completion'].mean()) / gks['Pass Completion'].std()
gkZSaves = (aveClubGkSaves - gks['Saves / 90'].mean()) / gks['Saves / 90'].std()

gkZ = np.array([
    gkZPass,
    gkZSaves
])

#Heat map
rows = ['Pass completion (%)', 'Saves / 90']
cols = elites

fig, ax = plt.subplots()
im = ax.imshow(gkZ, cmap="RdBu", vmin=-1, vmax=1)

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
#Text matrix - raw (per-90) data
defs['Pass Completion'] = defs['Pass Completion'].str.replace('%', '', regex = False)
defs['Pass Completion'] = defs['Pass Completion'].astype(float)
aveClubDefPass = [None] * 7
for i in range(len(aveClubDefPass)):
    aveClubDefPass[i] = (defs.loc[defs['Club'] == elites[i], 'Pass Completion']).mean()

defs['Minutes (Total, Previous Year)'] = defs['Minutes (Total, Previous Year)'].str.replace(',', '', regex = False)
defs['Minutes (Total, Previous Year)'] = defs['Minutes (Total, Previous Year)'].astype(float)
defs['Tackles Won / 90'] = (defs['Tackles Won'] / defs['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
aveClubDefTackles = [None] * 7
for i in range(len(aveClubDefTackles)):
    aveClubDefTackles[i] = (defs.loc[defs['Club'] == elites[i], 'Tackles Won / 90']).mean()

defs['Final-Third Wins / 90'] = (defs['Possession Won in Final Third'] / defs['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
aveClubDefFT = [None] * 7
for i in range(len(aveClubDefFT)):
    aveClubDefFT[i] = (defs.loc[defs['Club'] == elites[i], 'Final-Third Wins / 90']).mean()

defs['Blocked Shots / 90'] = (defs['Blocked Shots'] / defs['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
aveClubDefBS = [None] * 7
for i in range(len(aveClubDefBS)):
    aveClubDefBS[i] = (defs.loc[defs['Club'] == elites[i], 'Blocked Shots / 90']).mean()

defAves = np.array([
    aveClubDefPass,
    aveClubDefTackles,
    aveClubDefFT,
    aveClubDefBS
])

#Color matrix
defZPass = (aveClubDefPass - defs['Pass Completion'].mean()) / defs['Pass Completion'].std()
defZTackles = (aveClubDefTackles - defs['Tackles Won / 90'].mean()) / defs['Tackles Won / 90'].std()
defZFT = (aveClubDefFT - defs['Final-Third Wins / 90'].mean()) / defs['Final-Third Wins / 90'].std()
defZBS = (aveClubDefBS - defs['Blocked Shots / 90'].mean()) / defs['Blocked Shots / 90'].std()

defZ = np.array([
    defZPass,
    defZTackles,
    defZFT,
    defZBS
])

#Heat map
rows = ['Pass completion (%)', 'Tackles won / 90', 'Possession won in the final third', 'Blocked shots']
cols = elites

fig, ax = plt.subplots()
im = ax.imshow(defZ, cmap="RdBu", vmin=-1, vmax=1)

cbar = ax.figure.colorbar(im, ax=ax)
cbar.ax.set_ylabel("z-score", rotation=-90, va="bottom")

ax.set_xticks(np.arange(len(cols)), labels=cols)
ax.set_yticks(np.arange(len(rows)), labels=rows)

for i in range(len(rows)):
    for j in range(len(cols)):
        ax.text(j, i, f"{defAves[i, j]:.2f}", ha="center", va="center", color="black")

ax.set_title("Average Signing by Club - Defender, All Years")
plt.xticks(rotation = 90)
fig.tight_layout()
plt.show()


#MIDFIELDERS
#Text matrix - raw (per-90) data
mids['Pass Completion'] = mids['Pass Completion'].str.replace('%', '', regex = False)
mids['Pass Completion'] = mids['Pass Completion'].astype(float)
aveClubMidPass = [None] * 7
for i in range(len(aveClubMidPass)):
    aveClubMidPass[i] = (mids.loc[mids['Club'] == elites[i], 'Pass Completion']).mean()

mids['Minutes (Total, Previous Year)'] = mids['Minutes (Total, Previous Year)'].str.replace(',', '', regex = False)
mids['Minutes (Total, Previous Year)'] = mids['Minutes (Total, Previous Year)'].astype(float)
mids['Tackles Won / 90'] = (mids['Tackles Won'] / mids['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
aveClubMidTackles = [None] * 7
for i in range(len(aveClubMidTackles)):
    aveClubMidTackles[i] = (mids.loc[mids['Club'] == elites[i], 'Tackles Won / 90']).mean()

mids['Goals / 90'] = (mids['Goals'] / mids['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
aveClubMidGoals = [None] * 7
for i in range(len(aveClubMidGoals)):
    aveClubMidGoals[i] = (mids.loc[mids['Club'] == elites[i], 'Goals / 90']).mean()

mids['Shooting Accuracy'] = mids['Shooting Accuracy'].str.replace('%', '', regex = False)
mids['Shooting Accuracy'] = mids['Shooting Accuracy'].astype(float)
aveClubMidSA = [None] * 7
for i in range(len(aveClubMidSA)):
    aveClubMidSA[i] = (mids.loc[mids['Club'] == elites[i], 'Shooting Accuracy']).mean()

midAves = np.array([
    aveClubMidPass,
    aveClubMidTackles,
    aveClubMidGoals,
    aveClubMidSA
])

#Color matrix
midZPass = (aveClubMidPass - mids['Pass Completion'].mean()) / mids['Pass Completion'].std()
midZTackles = (aveClubMidTackles - mids['Tackles Won / 90'].mean()) / mids['Tackles Won / 90'].std()
midZGoals = (aveClubMidGoals - mids['Goals / 90'].mean()) / mids['Goals / 90'].std()
midZSA = (aveClubMidSA - mids['Shooting Accuracy'].mean()) / mids['Shooting Accuracy'].std()

midZ = np.array([
    midZPass,
    midZTackles,
    midZGoals,
    midZSA
])

#Heat map
rows = ['Pass completion (%)', 'Tackles won / 90', 'Goals / 90', 'Shooting accuracy (%)']
cols = elites

fig, ax = plt.subplots()
im = ax.imshow(midZ, cmap="RdBu", vmin=-1, vmax=1)

cbar = ax.figure.colorbar(im, ax=ax)
cbar.ax.set_ylabel("z-score", rotation=-90, va="bottom")

ax.set_xticks(np.arange(len(cols)), labels=cols)
ax.set_yticks(np.arange(len(rows)), labels=rows)

for i in range(len(rows)):
    for j in range(len(cols)):
        ax.text(j, i, f"{midAves[i, j]:.2f}", ha="center", va="center", color="black")

ax.set_title("Average Signing by Club - Midfielder, All Years")
plt.xticks(rotation = 90)
fig.tight_layout()
plt.show()


#FORWARDS
#Text matrix - raw (per-90) data
forwards['Pass Completion'] = forwards['Pass Completion'].str.replace('%', '', regex = False)
forwards['Pass Completion'] = forwards['Pass Completion'].astype(float)
aveClubForwardPass = [None] * 7
for i in range(len(aveClubForwardPass)):
    aveClubForwardPass[i] = (forwards.loc[forwards['Club'] == elites[i], 'Pass Completion']).mean()

forwards['Minutes (Total, Previous Year)'] = forwards['Minutes (Total, Previous Year)'].str.replace(',', '', regex = False)
forwards['Minutes (Total, Previous Year)'] = forwards['Minutes (Total, Previous Year)'].astype(float)
forwards['Penalties / 90'] = (forwards['Penalties'] / forwards['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
aveClubForwardPens = [None] * 7
for i in range(len(aveClubForwardPens)):
    aveClubForwardPens[i] = (forwards.loc[forwards['Club'] == elites[i], 'Penalties / 90']).mean()

forwards['Goals / 90'] = (forwards['Goals'] / forwards['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
aveClubForwardGoals = [None] * 7
for i in range(len(aveClubForwardGoals)):
    aveClubForwardGoals[i] = (forwards.loc[forwards['Club'] == elites[i], 'Goals / 90']).mean()

forwards['Shooting Accuracy'] = forwards['Shooting Accuracy'].str.replace('%', '', regex = False)
forwards['Shooting Accuracy'] = forwards['Shooting Accuracy'].astype(float)
aveClubForwardSA = [None] * 7
for i in range(len(aveClubForwardSA)):
    aveClubForwardSA[i] = (forwards.loc[forwards['Club'] == elites[i], 'Shooting Accuracy']).mean()

forwardAves = np.array([
    aveClubForwardPass,
    aveClubForwardPens,
    aveClubForwardGoals,
    aveClubForwardSA
])

#Color matrix
forwardZPass = (aveClubForwardPass - forwards['Pass Completion'].mean()) / forwards['Pass Completion'].std()
forwardZPens = (aveClubForwardPens - forwards['Penalties / 90'].mean()) / forwards['Penalties / 90'].std()
forwardZGoals = (aveClubForwardGoals - forwards['Goals / 90'].mean()) / forwards['Goals / 90'].std()
forwardZSA = (aveClubForwardSA - forwards['Shooting Accuracy'].mean()) / forwards['Shooting Accuracy'].std()

forwardZ = np.array([
    forwardZPass,
    forwardZPens,
    forwardZGoals,
    forwardZSA
])

#Heat map
rows = ['Pass completion (%)', 'Penalties / 90', 'Goals / 90', 'Shooting accuracy (%)']
cols = elites

fig, ax = plt.subplots()
im = ax.imshow(forwardZ, cmap="RdBu", vmin=-1, vmax=1)

cbar = ax.figure.colorbar(im, ax=ax)
cbar.ax.set_ylabel("z-score", rotation=-90, va="bottom")

ax.set_xticks(np.arange(len(cols)), labels=cols)
ax.set_yticks(np.arange(len(rows)), labels=rows)

for i in range(len(rows)):
    for j in range(len(cols)):
        ax.text(j, i, f"{forwardAves[i, j]:.2f}", ha="center", va="center", color="black")

ax.set_title("Average Signing by Club - Forward, All Years")
plt.xticks(rotation = 90)
fig.tight_layout()
plt.show()