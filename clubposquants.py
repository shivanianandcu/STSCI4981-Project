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

arsenal = eliteStats.loc[eliteStats['Club'] == 'Arsenal']
barcelona = eliteStats.loc[eliteStats['Club'] == 'Barcelona']
bayern = eliteStats.loc[eliteStats['Club'] == 'Bayern Munich']
inter = eliteStats.loc[eliteStats['Club'] == 'Inter Milan']
mc = eliteStats.loc[eliteStats['Club'] == 'Manchester City']
psg = eliteStats.loc[eliteStats['Club'] == 'Paris Saint-Germain']
rm = eliteStats.loc[eliteStats['Club'] == 'Real Madrid']

forwards = eliteStats.loc[eliteStats['Position'] == 'Forward']
mids = eliteStats.loc[eliteStats['Position'] == 'Midfielder']
defs = eliteStats.loc[eliteStats['Position'] == 'Defender']
gks = eliteStats.loc[eliteStats['Position'] == 'Goalkeeper']

arsForwards = forwards.loc[forwards['Club'] == 'Arsenal']
barcForwards = forwards.loc[forwards['Club'] == 'Barcelona']
bayForwards = forwards.loc[forwards['Club'] == 'Bayern Munich']
interForwards = forwards.loc[forwards['Club'] == 'Inter Milan']
mcForwards = forwards.loc[forwards['Club'] == 'Manchester City']
psgForwards = forwards.loc[forwards['Club'] == 'Paris Saint-Germain']
rmForwards = forwards.loc[forwards['Club'] == 'Real Madrid']

arsMids = mids.loc[mids['Club'] == 'Arsenal']
barcMids = mids.loc[mids['Club'] == 'Barcelona']
bayMids = mids.loc[mids['Club'] == 'Bayern Munich']
interMids = mids.loc[mids['Club'] == 'Inter Milan']
mcMids = mids.loc[mids['Club'] == 'Manchester City']
psgMids = mids.loc[mids['Club'] == 'Paris Saint-Germain']
rmMids = mids.loc[mids['Club'] == 'Real Madrid']

arsDefs = defs.loc[defs['Club'] == 'Arsenal']
barcDefs = defs.loc[defs['Club'] == 'Barcelona']
bayDefs = defs.loc[defs['Club'] == 'Bayern Munich']
interDefs = defs.loc[defs['Club'] == 'Inter Milan']
mcDefs = defs.loc[defs['Club'] == 'Manchester City']
psgDefs = defs.loc[defs['Club'] == 'Paris Saint-Germain']
rmDefs = defs.loc[defs['Club'] == 'Real Madrid']

arsGks = gks.loc[gks['Club'] == 'Arsenal']
barcGks = gks.loc[gks['Club'] == 'Barcelona']
bayGks = gks.loc[gks['Club'] == 'Bayern Munich']
interGks = gks.loc[gks['Club'] == 'Inter Milan']
mcGks = gks.loc[gks['Club'] == 'Manchester City']
psgGks = gks.loc[gks['Club'] == 'Paris Saint-Germain']
rmGks = gks.loc[gks['Club'] == 'Real Madrid']

#ARSENAL TRANSFER QUANTITIES BY POSITION AND YEAR
arsForwardCounts = [None] * 5
for i in range(len(years)):
    arsForwardCounts[i] = len(arsForwards.loc[arsForwards['Year of Transfer'] == years[i]])
print(arsForwardCounts)

arsMidCounts = [None] * 5
for i in range(len(years)):
    arsMidCounts[i] = len(arsMids.loc[arsMids['Year of Transfer'] == years[i]])
print(arsMidCounts)

arsDefCounts = [None] * 5
for i in range(len(years)):
    arsDefCounts[i] = len(arsDefs.loc[arsDefs['Year of Transfer'] == years[i]])
print(arsDefCounts)

arsGkCounts = [None] * 5
for i in range(len(years)):
    arsGkCounts[i] = len(arsGks.loc[arsGks['Year of Transfer'] == years[i]])
print(arsGkCounts)

arsPosData = np.array([
    arsForwardCounts,
    arsMidCounts,
    arsDefCounts,
    arsGkCounts
])

rows = ['Forward', 'Midfielder', 'Defender', 'Goalkeeper']
cols = ['2022', '2023', '2024', '2025', '2026']

fig, ax = plt.subplots()
im = ax.imshow(arsPosData, cmap="Blues")

cbar = ax.figure.colorbar(im, ax=ax)
cbar.ax.set_ylabel("Intensity", rotation=-90, va="bottom")

ax.set_xticks(np.arange(len(cols)), labels=cols)
ax.set_yticks(np.arange(len(rows)), labels=rows)

for i in range(len(rows)):
    for j in range(len(cols)):
        ax.text(j, i, arsPosData[i, j], ha="center", va="center", color="black")

ax.set_title("Number of Inbound Transfers Deals to Arsenal\nby Position (2022-2026)")
fig.tight_layout()
plt.show()


#BARCELONA TO VISUALLY COMPARE - NO STATISTICAL TESTING, TOO OUT OF MY DEPTH
barcForwardCounts = [None] * 5
for i in range(len(years)):
    barcForwardCounts[i] = len(barcForwards.loc[barcForwards['Year of Transfer'] == years[i]])
print(barcForwardCounts)

barcMidCounts = [None] * 5
for i in range(len(years)):
    barcMidCounts[i] = len(barcMids.loc[barcMids['Year of Transfer'] == years[i]])
print(barcMidCounts)

barcDefCounts = [None] * 5
for i in range(len(years)):
    barcDefCounts[i] = len(barcDefs.loc[barcDefs['Year of Transfer'] == years[i]])
print(barcDefCounts)

barcGkCounts = [None] * 5
for i in range(len(years)):
    barcGkCounts[i] = len(barcGks.loc[barcGks['Year of Transfer'] == years[i]])
print(barcGkCounts)

barcPosData = np.array([
    barcForwardCounts,
    barcMidCounts,
    barcDefCounts,
    barcGkCounts
])

rows = ['Forward', 'Midfielder', 'Defender', 'Goalkeeper']
cols = ['2022', '2023', '2024', '2025', '2026']

fig, ax = plt.subplots()
im = ax.imshow(barcPosData, cmap="Greens")

cbar = ax.figure.colorbar(im, ax=ax)
cbar.ax.set_ylabel("Intensity", rotation=-90, va="bottom")

ax.set_xticks(np.arange(len(cols)), labels=cols)
ax.set_yticks(np.arange(len(rows)), labels=rows)

for i in range(len(rows)):
    for j in range(len(cols)):
        ax.text(j, i, barcPosData[i, j], ha="center", va="center", color="black")

ax.set_title("Number of Inbound Transfers Deals to Barcelona\nby Position (2022-2026)")
fig.tight_layout()
plt.show()


#BAYERN
bayForwardCounts = [None] * 5
for i in range(len(years)):
    bayForwardCounts[i] = len(bayForwards.loc[bayForwards['Year of Transfer'] == years[i]])
print(bayForwardCounts)

bayMidCounts = [None] * 5
for i in range(len(years)):
    bayMidCounts[i] = len(bayMids.loc[bayMids['Year of Transfer'] == years[i]])
print(bayMidCounts)

bayDefCounts = [None] * 5
for i in range(len(years)):
    bayDefCounts[i] = len(bayDefs.loc[bayDefs['Year of Transfer'] == years[i]])
print(bayDefCounts)

bayGkCounts = [None] * 5
for i in range(len(years)):
    bayGkCounts[i] = len(bayGks.loc[bayGks['Year of Transfer'] == years[i]])
print(bayGkCounts)

bayPosData = np.array([
    bayForwardCounts,
    bayMidCounts,
    bayDefCounts,
    bayGkCounts
])

rows = ['Forward', 'Midfielder', 'Defender', 'Goalkeeper']
cols = ['2022', '2023', '2024', '2025', '2026']

fig, ax = plt.subplots()
im = ax.imshow(bayPosData, cmap="Greys")

cbar = ax.figure.colorbar(im, ax=ax)
cbar.ax.set_ylabel("Intensity", rotation=-90, va="bottom")

ax.set_xticks(np.arange(len(cols)), labels=cols)
ax.set_yticks(np.arange(len(rows)), labels=rows)

for i in range(len(rows)):
    for j in range(len(cols)):
        ax.text(j, i, bayPosData[i, j], ha="center", va="center", color="black")

ax.set_title("Number of Inbound Transfers Deals to Bayern Munich\nby Position (2022-2026)")
fig.tight_layout()
plt.show()


#INTER
interForwardCounts = [None] * 5
for i in range(len(years)):
    interForwardCounts[i] = len(interForwards.loc[interForwards['Year of Transfer'] == years[i]])
print(interForwardCounts)

interMidCounts = [None] * 5
for i in range(len(years)):
    interMidCounts[i] = len(interMids.loc[interMids['Year of Transfer'] == years[i]])
print(interMidCounts)

interDefCounts = [None] * 5
for i in range(len(years)):
    interDefCounts[i] = len(interDefs.loc[interDefs['Year of Transfer'] == years[i]])
print(interDefCounts)

interGkCounts = [None] * 5
for i in range(len(years)):
    interGkCounts[i] = len(interGks.loc[interGks['Year of Transfer'] == years[i]])
print(interGkCounts)

interPosData = np.array([
    interForwardCounts,
    interMidCounts,
    interDefCounts,
    interGkCounts
])

rows = ['Forward', 'Midfielder', 'Defender', 'Goalkeeper']
cols = ['2022', '2023', '2024', '2025', '2026']

fig, ax = plt.subplots()
im = ax.imshow(interPosData, cmap="Purples")

cbar = ax.figure.colorbar(im, ax=ax)
cbar.ax.set_ylabel("Intensity", rotation=-90, va="bottom")

ax.set_xticks(np.arange(len(cols)), labels=cols)
ax.set_yticks(np.arange(len(rows)), labels=rows)

for i in range(len(rows)):
    for j in range(len(cols)):
        ax.text(j, i, interPosData[i, j], ha="center", va="center", color="black")

ax.set_title("Number of Inbound Transfers Deals to Inter Milan\nby Position (2022-2026)")
fig.tight_layout()
plt.show()


#MANCHESTER CITY
mcForwardCounts = [None] * 5
for i in range(len(years)):
    mcForwardCounts[i] = len(mcForwards.loc[mcForwards['Year of Transfer'] == years[i]])
print(mcForwardCounts)

mcMidCounts = [None] * 5
for i in range(len(years)):
    mcMidCounts[i] = len(mcMids.loc[mcMids['Year of Transfer'] == years[i]])
print(mcMidCounts)

mcDefCounts = [None] * 5
for i in range(len(years)):
    mcDefCounts[i] = len(mcDefs.loc[mcDefs['Year of Transfer'] == years[i]])
print(mcDefCounts)

mcGkCounts = [None] * 5
for i in range(len(years)):
    mcGkCounts[i] = len(mcGks.loc[mcGks['Year of Transfer'] == years[i]])
print(mcGkCounts)

mcPosData = np.array([
    mcForwardCounts,
    mcMidCounts,
    mcDefCounts,
    mcGkCounts
])

rows = ['Forward', 'Midfielder', 'Defender', 'Goalkeeper']
cols = ['2022', '2023', '2024', '2025', '2026']

fig, ax = plt.subplots()
im = ax.imshow(mcPosData, cmap="Oranges")

cbar = ax.figure.colorbar(im, ax=ax)
cbar.ax.set_ylabel("Intensity", rotation=-90, va="bottom")

ax.set_xticks(np.arange(len(cols)), labels=cols)
ax.set_yticks(np.arange(len(rows)), labels=rows)

for i in range(len(rows)):
    for j in range(len(cols)):
        ax.text(j, i, mcPosData[i, j], ha="center", va="center", color="black")

ax.set_title("Number of Inbound Transfers Deals to Manchester City\nby Position (2022-2026)")
fig.tight_layout()
plt.show()


#PARIS SAINT-GERMAIN
psgForwardCounts = [None] * 5
for i in range(len(years)):
    psgForwardCounts[i] = len(psgForwards.loc[psgForwards['Year of Transfer'] == years[i]])
print(psgForwardCounts)

psgMidCounts = [None] * 5
for i in range(len(years)):
    psgMidCounts[i] = len(psgMids.loc[psgMids['Year of Transfer'] == years[i]])
print(psgMidCounts)

psgDefCounts = [None] * 5
for i in range(len(years)):
    psgDefCounts[i] = len(psgDefs.loc[psgDefs['Year of Transfer'] == years[i]])
print(psgDefCounts)

psgGkCounts = [None] * 5
for i in range(len(years)):
    psgGkCounts[i] = len(psgGks.loc[psgGks['Year of Transfer'] == years[i]])
print(psgGkCounts)

psgPosData = np.array([
    psgForwardCounts,
    psgMidCounts,
    psgDefCounts,
    psgGkCounts
])

rows = ['Forward', 'Midfielder', 'Defender', 'Goalkeeper']
cols = ['2022', '2023', '2024', '2025', '2026']

fig, ax = plt.subplots()
im = ax.imshow(psgPosData, cmap="Reds")

cbar = ax.figure.colorbar(im, ax=ax)
cbar.ax.set_ylabel("Intensity", rotation=-90, va="bottom")

ax.set_xticks(np.arange(len(cols)), labels=cols)
ax.set_yticks(np.arange(len(rows)), labels=rows)

for i in range(len(rows)):
    for j in range(len(cols)):
        ax.text(j, i, psgPosData[i, j], ha="center", va="center", color="black")

ax.set_title("Number of Inbound Transfers Deals to Paris Saint-Germain\nby Position (2022-2026)")
fig.tight_layout()
plt.show()


#REAL MADRID
rmForwardCounts = [None] * 5
for i in range(len(years)):
    rmForwardCounts[i] = len(rmForwards.loc[rmForwards['Year of Transfer'] == years[i]])
print(rmForwardCounts)

rmMidCounts = [None] * 5
for i in range(len(years)):
    rmMidCounts[i] = len(rmMids.loc[rmMids['Year of Transfer'] == years[i]])
print(rmMidCounts)

rmDefCounts = [None] * 5
for i in range(len(years)):
    rmDefCounts[i] = len(rmDefs.loc[rmDefs['Year of Transfer'] == years[i]])
print(rmDefCounts)

rmGkCounts = [None] * 5
for i in range(len(years)):
    rmGkCounts[i] = len(rmGks.loc[rmGks['Year of Transfer'] == years[i]])
print(rmGkCounts)

rmPosData = np.array([
    rmForwardCounts,
    rmMidCounts,
    rmDefCounts,
    rmGkCounts
])

rows = ['Forward', 'Midfielder', 'Defender', 'Goalkeeper']
cols = ['2022', '2023', '2024', '2025', '2026']

fig, ax = plt.subplots()
im = ax.imshow(rmPosData, cmap="viridis")

cbar = ax.figure.colorbar(im, ax=ax)
cbar.ax.set_ylabel("Intensity", rotation=-90, va="bottom")

ax.set_xticks(np.arange(len(cols)), labels=cols)
ax.set_yticks(np.arange(len(rows)), labels=rows)

for i in range(len(rows)):
    for j in range(len(cols)):
        ax.text(j, i, rmPosData[i, j], ha="center", va="center", color="black")

ax.set_title("Number of Inbound Transfers Deals to Real Madrid\nby Position (2022-2026)")
fig.tight_layout()
plt.show()