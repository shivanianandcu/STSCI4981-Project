import pandas as pd
import seaborn as sns
#import duckdb
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import numpy as np
import statistics
from scipy.stats import pearsonr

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

#RECLASSIFIED SOME VARIABLES AS NUMERICAL
eliteStats['Minutes (Total, Previous Year)'] = eliteStats['Minutes (Total, Previous Year)'].str.replace(',', '', regex = False)
eliteStats['Minutes (Total, Previous Year)'] = eliteStats['Minutes (Total, Previous Year)'].astype(float)
eliteStats['Pass Completion'] = eliteStats['Pass Completion'].str.replace('%', '', regex = False)
eliteStats['Pass Completion'] = eliteStats['Pass Completion'].astype(float)
eliteStats['Shooting Accuracy'] = eliteStats['Shooting Accuracy'].str.replace('%', '', regex = False)
eliteStats['Shooting Accuracy'] = eliteStats['Shooting Accuracy'].astype(float)

eliteStats['Saves / 90'] = (eliteStats['Saves'] / eliteStats['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
eliteStats['Tackles Won / 90'] = (eliteStats['Tackles Won'] / eliteStats['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
eliteStats['Final-Third Wins / 90'] = (eliteStats['Possession Won in Final Third'] / eliteStats['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
eliteStats['Blocked Shots / 90'] = (eliteStats['Blocked Shots'] / eliteStats['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
eliteStats['Penalties / 90'] = (eliteStats['Penalties'] / eliteStats['Minutes (Total, Previous Year)'].replace(0, np.nan))*90
eliteStats['Goals / 90'] = (eliteStats['Goals'] / eliteStats['Minutes (Total, Previous Year)'].replace(0, np.nan))*90

#GKs: Saves vs Transfer Fee, FREE TRANSFERS INCLUDED
gks['Minutes (Total, Previous Year)'] = gks['Minutes (Total, Previous Year)'].str.replace(',', '', regex = False)
gks['Minutes (Total, Previous Year)'] = gks['Minutes (Total, Previous Year)'].astype(float)
gks['Saves / 90'] = (gks['Saves'] / gks['Minutes (Total, Previous Year)'].replace(0, np.nan))*90

r, p_value = pearsonr(gks['Saves / 90'], gks['Transfer Fee'])
plt.figure(figsize=(8, 5))
plt.scatter(gks['Saves / 90'], gks['Transfer Fee'], color = 'red')
stats_text = f"Pearson $r$ = {r:.2f}\n$p$-value = {p_value:.2e}"
plt.text(
    0.5,
    0.95,
    stats_text,
    transform=plt.gca().transAxes, 
    fontsize=12,
    ha = 'center',
    va='top'
)

plt.ylim(top = max(eliteStats['Transfer Fee']))
plt.xlabel('Number of Saves per 90 min')
plt.ylabel('Transfer Fee (millions of USD)')
plt.title('Goalkeepers Elite Club Transfer Fees vs. Saves/90\nin the Prior Season')
#plt.show()


#Defenders: Final-Third Wins vs Transfer Fees, FREE TRANSFERS INCLUDED
defs['Minutes (Total, Previous Year)'] = defs['Minutes (Total, Previous Year)'].str.replace(',', '', regex = False)
defs['Minutes (Total, Previous Year)'] = defs['Minutes (Total, Previous Year)'].astype(float)
defs['Final-Third Wins / 90'] = (defs['Possession Won in Final Third'] / defs['Minutes (Total, Previous Year)'].replace(0, np.nan))*90

r, p_value = pearsonr(defs['Final-Third Wins / 90'], defs['Transfer Fee'])
plt.figure(figsize=(8, 5))
plt.scatter(defs['Final-Third Wins / 90'], defs['Transfer Fee'], color = 'orange')
stats_text = f"Pearson $r$ = {r:.2f}\n$p$-value = {p_value:.2e}"
plt.text(
    0.5,
    0.95,
    stats_text,
    transform=plt.gca().transAxes, 
    fontsize=12,
    ha = 'center',
    va='top'
)

plt.ylim(top = max(eliteStats['Transfer Fee']))
plt.xlabel('Possession Won in the Final Third per 90 min')
plt.ylabel('Transfer Fee (millions of USD)')
plt.title('Defenders Elite Club Transfer Fees vs. Final-Third Wins/90\nin the Prior Season')
#plt.show()


#Defenders: Blocked Shots / 90 vs Transfer Fees, FREE TRANSFERS INCLUDED
defs['Blocked Shots / 90'] = (defs['Blocked Shots'] / defs['Minutes (Total, Previous Year)'].replace(0, np.nan))*90

r, p_value = pearsonr(defs['Blocked Shots / 90'], defs['Transfer Fee'])
plt.figure(figsize=(8, 5))
plt.scatter(defs['Blocked Shots / 90'], defs['Transfer Fee'], color = 'pink')
stats_text = f"Pearson $r$ = {r:.2f}\n$p$-value = {p_value:.2e}"
plt.text(
    0.5,
    0.95,
    stats_text,
    transform=plt.gca().transAxes, 
    fontsize=12,
    ha = 'center',
    va='top'
)

plt.ylim(top = max(eliteStats['Transfer Fee']))
plt.xlabel('Shots Blocked per 90 min')
plt.ylabel('Transfer Fee (millions of USD)')
plt.title('Defenders Elite Club Transfer Fees vs. Blocked Shots/90\nin the Prior Season')
#plt.show()


#Forwards: Penalties / 90 vs Transfer Fees, FREE TRANSFERS INCLUDED
forwards['Minutes (Total, Previous Year)'] = forwards['Minutes (Total, Previous Year)'].str.replace(',', '', regex = False)
forwards['Minutes (Total, Previous Year)'] = forwards['Minutes (Total, Previous Year)'].astype(float)
forwards['Penalties / 90'] = (forwards['Penalties'] / forwards['Minutes (Total, Previous Year)'].replace(0, np.nan))*90

r, p_value = pearsonr(forwards['Penalties / 90'], forwards['Transfer Fee'])
plt.figure(figsize=(8, 5))
plt.scatter(forwards['Penalties / 90'], forwards['Transfer Fee'], color = 'green')
stats_text = f"Pearson $r$ = {r:.2f}\n$p$-value = {p_value:.2e}"
plt.text(
    0.5,
    0.95,
    stats_text,
    transform=plt.gca().transAxes, 
    fontsize=12,
    ha = 'center',
    va='top'
)

plt.ylim(top = max(eliteStats['Transfer Fee']))
plt.xlabel('Penalty Shots Scored per 90 min')
plt.ylabel('Transfer Fee (millions of USD)')
plt.title('Forwards Elite Club Transfer Fees vs. Penalties/90\nin the Prior Season')
#plt.show()


#Forwards: Shooting Accuracy vs Transfer Fees, FREE TRANSFERS INCLUDED
forwards['Shooting Accuracy'] = forwards['Shooting Accuracy'].str.replace('%', '', regex = False)
forwards['Shooting Accuracy'] = forwards['Shooting Accuracy'].astype(float)

r, p_value = pearsonr(forwards['Shooting Accuracy'], forwards['Transfer Fee'])
plt.figure(figsize=(8, 5))
plt.scatter(forwards['Shooting Accuracy'], forwards['Transfer Fee'], color = 'blue')
stats_text = f"Pearson $r$ = {r:.2f}\n$p$-value = {p_value:.2e}"
plt.text(
    0.5,
    0.95,
    stats_text,
    transform=plt.gca().transAxes, 
    fontsize=12,
    ha = 'center',
    va='top'
)

plt.ylim(top = max(eliteStats['Transfer Fee']))
plt.xlabel('Shooting Accuracy (%)')
plt.ylabel('Transfer Fee (millions of USD)')
plt.title('Forwards Elite Club Transfer Fees vs. Shooting Accuracy\nin the Prior Season')
#plt.show()


#Defenders: Blocked Shots / 90 vs Transfer Fees, FREE TRANSFERS EXCLUDED
paidDefs = defs[defs['Transfer Fee'] > 0]

r, p_value = pearsonr(paidDefs['Blocked Shots / 90'], paidDefs['Transfer Fee'])
plt.figure(figsize=(8, 5))
plt.scatter(paidDefs['Blocked Shots / 90'], paidDefs['Transfer Fee'], color = 'pink')
stats_text = f"Pearson $r$ = {r:.2f}\n$p$-value = {p_value:.2e}"
plt.text(
    0.5,
    0.95,
    stats_text,
    transform=plt.gca().transAxes, 
    fontsize=12,
    ha = 'center',
    va='top'
)

plt.ylim(top = max(eliteStats['Transfer Fee']))
plt.xlabel('Shots Blocked per 90 min')
plt.ylabel('Transfer Fee (millions of USD)')
plt.title('Defenders Elite Club Transfer Fees vs. Blocked Shots/90\nin the Prior Season, Paid Transfers Only')
#plt.show()


#Forwards: Penalties / 90 vs Transfer Fees, FREE TRANSFERS EXCLUDED
paidForwards = forwards[forwards['Transfer Fee'] > 0]

r, p_value = pearsonr(paidForwards['Penalties / 90'], paidForwards['Transfer Fee'])
plt.figure(figsize=(8, 5))
plt.scatter(paidForwards['Penalties / 90'], paidForwards['Transfer Fee'], color = 'green')
stats_text = f"Pearson $r$ = {r:.2f}\n$p$-value = {p_value:.2e}"
plt.text(
    0.5,
    0.95,
    stats_text,
    transform=plt.gca().transAxes, 
    fontsize=12,
    ha = 'center',
    va='top'
)

plt.ylim(top = max(eliteStats['Transfer Fee']))
plt.xlabel('Penalty Shots Scored per 90 min')
plt.ylabel('Transfer Fee (millions of USD)')
plt.title('Forwards Elite Club Transfer Fees vs. Penalties/90\nin the Prior Season, Paid Transfers Only')
#plt.show()


#Forwards: Shooting Accuracy vs Transfer Fees, FREE TRANSFERS EXCLUDED
r, p_value = pearsonr(paidForwards['Shooting Accuracy'], paidForwards['Transfer Fee'])
plt.figure(figsize=(8, 5))
plt.scatter(paidForwards['Shooting Accuracy'], paidForwards['Transfer Fee'], color = 'blue')
stats_text = f"Pearson $r$ = {r:.2f}\n$p$-value = {p_value:.2e}"
plt.text(
    0.5,
    0.95,
    stats_text,
    transform=plt.gca().transAxes, 
    fontsize=12,
    ha = 'center',
    va='top'
)

plt.ylim(top = max(eliteStats['Transfer Fee']))
plt.xlabel('Shooting Accuracy (%)')
plt.ylabel('Transfer Fee (millions of USD)')
plt.title('Forwards Elite Club Transfer Fees vs. Shooting Accuracy\nin the Prior Season, Paid Transfers Only')
#plt.show()


#INDIVIDUAL CLUBS: SKILL VS TRANSFER FEES
#PSG Midfielders: Tackles / 90 vs Transfer Fee
mids['Minutes (Total, Previous Year)'] = mids['Minutes (Total, Previous Year)'].str.replace(',', '', regex = False)
mids['Minutes (Total, Previous Year)'] = mids['Minutes (Total, Previous Year)'].astype(float)

psgMids = mids.loc[mids['Club'] == 'Paris Saint-Germain']
psgMids['Tackles Won / 90'] = (psgMids['Tackles Won'] / psgMids['Minutes (Total, Previous Year)'].replace(0, np.nan))*90

r, p_value = pearsonr(psgMids['Tackles Won / 90'], psgMids['Transfer Fee'])
plt.figure(figsize=(8, 5))
plt.scatter(psgMids['Tackles Won / 90'], psgMids['Transfer Fee'], color = 'purple')
stats_text = f"Pearson $r$ = {r:.2f}\n$p$-value = {p_value:.2e}"
plt.text(
    0.5,
    0.95,
    stats_text,
    transform=plt.gca().transAxes, 
    fontsize=12,
    ha = 'center',
    va='top'
)
m, b = np.polyfit(psgMids['Tackles Won / 90'], psgMids['Transfer Fee'], 1)
plt.plot(psgMids['Tackles Won / 90'], m * psgMids['Tackles Won / 90'] + b, color="red", linestyle="--", label="Line of Best Fit")

plt.ylim(top = max(eliteStats['Transfer Fee']))
plt.xlabel('Tackles Won per 90 min')
plt.ylabel('Transfer Fee (millions of USD)')
plt.title('Paris Saint-Germain Midfielder Transfer Fees vs. Tackles Won/90\nin the Prior Season')
plt.legend()
plt.show()


#MC GKs: Saves / 90 vs Transfer Fee
mcGks = gks.loc[gks['Club'] == 'Manchester City']

r, p_value = pearsonr(mcGks['Saves / 90'], mcGks['Transfer Fee'])
plt.figure(figsize=(8, 5))
plt.scatter(mcGks['Saves / 90'], mcGks['Transfer Fee'], color = 'gray')
stats_text = f"Pearson $r$ = {r:.2f}\n$p$-value = {p_value:.2e}"
plt.text(
    0.5,
    0.95,
    stats_text,
    transform=plt.gca().transAxes, 
    fontsize=12,
    ha = 'center',
    va='top'
)
m, b = np.polyfit(mcGks['Saves / 90'], mcGks['Transfer Fee'], 1)
plt.plot(mcGks['Saves / 90'], m * mcGks['Saves / 90'] + b, color="red", linestyle="--", label="Line of Best Fit")

plt.ylim(top = max(eliteStats['Transfer Fee']))
plt.xlabel('Number of Saves per 90 min')
plt.ylabel('Transfer Fee (millions of USD)')
plt.title('Manchester City Goalkeeper Transfer Fees vs. Saves/90\nin the Prior Season')
plt.legend()
plt.show()