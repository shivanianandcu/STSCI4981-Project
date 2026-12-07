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