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


#ALL CLUBS: MEDIAN TRANSFER QUANTITIES BY POSITION BY YEAR
medianForwards = pd.DataFrame({
    'Year': [2022, 2023, 2024, 2025, 2026],
    'Median Number of Inbound Transfer Deals Signed': None
})
for i in range(len(medianForwards)):
    medianForwards.loc[medianForwards.index[i], 'Median Number of Inbound Transfer Deals Signed'] = np.median([
        len(arsForwards.loc[arsForwards['Year of Transfer'] == medianForwards['Year'].iloc[i]]),
        len(barcForwards.loc[barcForwards['Year of Transfer'] == medianForwards['Year'].iloc[i]]),
        len(bayForwards.loc[bayForwards['Year of Transfer'] == medianForwards['Year'].iloc[i]]),
        len(interForwards.loc[interForwards['Year of Transfer'] == medianForwards['Year'].iloc[i]]),
        len(mcForwards.loc[mcForwards['Year of Transfer'] == medianForwards['Year'].iloc[i]]),
        len(psgForwards.loc[psgForwards['Year of Transfer'] == medianForwards['Year'].iloc[i]]),
        len(rmForwards.loc[rmForwards['Year of Transfer'] == medianForwards['Year'].iloc[i]])
    ])
medianForwards['Year'] = medianForwards['Year'].astype(str)
medianForwards['Median Number of Inbound Transfer Deals Signed'] = medianForwards['Median Number of Inbound Transfer Deals Signed'].astype(int)

medianMids = pd.DataFrame({
    'Year': [2022, 2023, 2024, 2025, 2026],
    'Median Number of Inbound Transfer Deals Signed': None
})
for i in range(len(medianMids)):
    medianMids.loc[medianMids.index[i], 'Median Number of Inbound Transfer Deals Signed'] = np.median([
        len(arsMids.loc[arsMids['Year of Transfer'] == medianMids['Year'].iloc[i]]),
        len(barcMids.loc[barcMids['Year of Transfer'] == medianMids['Year'].iloc[i]]),
        len(bayMids.loc[bayMids['Year of Transfer'] == medianMids['Year'].iloc[i]]),
        len(interMids.loc[interMids['Year of Transfer'] == medianMids['Year'].iloc[i]]),
        len(mcMids.loc[mcMids['Year of Transfer'] == medianMids['Year'].iloc[i]]),
        len(psgMids.loc[psgMids['Year of Transfer'] == medianMids['Year'].iloc[i]]),
        len(rmMids.loc[rmMids['Year of Transfer'] == medianMids['Year'].iloc[i]])
    ])
medianMids['Year'] = medianMids['Year'].astype(str)
medianMids['Median Number of Inbound Transfer Deals Signed'] = medianMids['Median Number of Inbound Transfer Deals Signed'].astype(int)

medianDefs = pd.DataFrame({
    'Year': [2022, 2023, 2024, 2025, 2026],
    'Median Number of Inbound Transfer Deals Signed': None
})
for i in range(len(medianDefs)):
    medianDefs.loc[medianDefs.index[i], 'Median Number of Inbound Transfer Deals Signed'] = np.median([
        len(arsDefs.loc[arsDefs['Year of Transfer'] == medianDefs['Year'].iloc[i]]),
        len(barcDefs.loc[barcDefs['Year of Transfer'] == medianDefs['Year'].iloc[i]]),
        len(bayDefs.loc[bayDefs['Year of Transfer'] == medianDefs['Year'].iloc[i]]),
        len(interDefs.loc[interDefs['Year of Transfer'] == medianDefs['Year'].iloc[i]]),
        len(mcDefs.loc[mcDefs['Year of Transfer'] == medianDefs['Year'].iloc[i]]),
        len(psgDefs.loc[psgDefs['Year of Transfer'] == medianDefs['Year'].iloc[i]]),
        len(rmDefs.loc[rmDefs['Year of Transfer'] == medianDefs['Year'].iloc[i]])
    ])
medianDefs['Year'] = medianDefs['Year'].astype(str)
medianDefs['Median Number of Inbound Transfer Deals Signed'] = medianDefs['Median Number of Inbound Transfer Deals Signed'].astype(int)

medianGks = pd.DataFrame({
    'Year': [2022, 2023, 2024, 2025, 2026],
    'Median Number of Inbound Transfer Deals Signed': None
})
for i in range(len(medianGks)):
    medianGks.loc[medianGks.index[i], 'Median Number of Inbound Transfer Deals Signed'] = np.median([
        len(arsGks.loc[arsGks['Year of Transfer'] == medianGks['Year'].iloc[i]]),
        len(barcGks.loc[barcGks['Year of Transfer'] == medianGks['Year'].iloc[i]]),
        len(bayGks.loc[bayGks['Year of Transfer'] == medianGks['Year'].iloc[i]]),
        len(interGks.loc[interGks['Year of Transfer'] == medianGks['Year'].iloc[i]]),
        len(mcGks.loc[mcGks['Year of Transfer'] == medianGks['Year'].iloc[i]]),
        len(psgGks.loc[psgGks['Year of Transfer'] == medianGks['Year'].iloc[i]]),
        len(rmGks.loc[rmGks['Year of Transfer'] == medianGks['Year'].iloc[i]])
    ])
medianGks['Year'] = medianGks['Year'].astype(str)
medianGks['Median Number of Inbound Transfer Deals Signed'] = medianGks['Median Number of Inbound Transfer Deals Signed'].astype(int)

posMedians = [medianForwards, medianMids, medianDefs, medianGks]
labels = ['Forwards', 'Midfielders', 'Defenders', 'Goalkeepers']
ySeries = [df.set_index('Year')['Median Number of Inbound Transfer Deals Signed'] for df in posMedians]
combined = pd.concat(ySeries, axis=1)
combined.columns = labels
ax = combined.plot.bar(rot=0, width=0.8, colormap = 'viridis')
ax.yaxis.set_major_locator(MaxNLocator(integer=True))
plt.title('Median Number of Inbound Transfer Deals Signed, All Clubs (2022-2026)')
plt.xlabel('Year')
plt.ylabel('Median Number of Inbound Transfer Deals Signed')
plt.legend()
#plt.show()


#ALL CLUBS: MEAN TRANSFER QUANTITIES BY POSITION BY YEAR
meanForwards = pd.DataFrame({
    'Year': [2022, 2023, 2024, 2025, 2026],
    'Mean Number of Inbound Transfer Deals Signed': None
})
for i in range(len(meanForwards)):
    meanForwards.loc[meanForwards.index[i], 'Mean Number of Inbound Transfer Deals Signed'] = pd.Series([
        len(arsForwards.loc[arsForwards['Year of Transfer'] == meanForwards['Year'].iloc[i]]),
        len(barcForwards.loc[barcForwards['Year of Transfer'] == meanForwards['Year'].iloc[i]]),
        len(bayForwards.loc[bayForwards['Year of Transfer'] == meanForwards['Year'].iloc[i]]),
        len(interForwards.loc[interForwards['Year of Transfer'] == meanForwards['Year'].iloc[i]]),
        len(mcForwards.loc[mcForwards['Year of Transfer'] == meanForwards['Year'].iloc[i]]),
        len(psgForwards.loc[psgForwards['Year of Transfer'] == meanForwards['Year'].iloc[i]]),
        len(rmForwards.loc[rmForwards['Year of Transfer'] == meanForwards['Year'].iloc[i]])]).mean()
        
meanForwards['Year'] = meanForwards['Year'].astype(str)

meanMids = pd.DataFrame({
    'Year': [2022, 2023, 2024, 2025, 2026],
    'Mean Number of Inbound Transfer Deals Signed': None
})
for i in range(len(meanMids)):
    meanMids.loc[meanMids.index[i], 'Mean Number of Inbound Transfer Deals Signed'] = pd.Series([
        len(arsMids.loc[arsMids['Year of Transfer'] == meanMids['Year'].iloc[i]]),
        len(barcMids.loc[barcMids['Year of Transfer'] == meanMids['Year'].iloc[i]]),
        len(bayMids.loc[bayMids['Year of Transfer'] == meanMids['Year'].iloc[i]]),
        len(interMids.loc[interMids['Year of Transfer'] == meanMids['Year'].iloc[i]]),
        len(mcMids.loc[mcMids['Year of Transfer'] == meanMids['Year'].iloc[i]]),
        len(psgMids.loc[psgMids['Year of Transfer'] == meanMids['Year'].iloc[i]]),
        len(rmMids.loc[rmMids['Year of Transfer'] == meanMids['Year'].iloc[i]])]).mean()
    
meanMids['Year'] = meanMids['Year'].astype(str)

meanDefs = pd.DataFrame({
    'Year': [2022, 2023, 2024, 2025, 2026],
    'Mean Number of Inbound Transfer Deals Signed': None
})
for i in range(len(meanDefs)):
    meanDefs.loc[meanDefs.index[i], 'Mean Number of Inbound Transfer Deals Signed'] = pd.Series([
        len(arsDefs.loc[arsDefs['Year of Transfer'] == meanDefs['Year'].iloc[i]]),
        len(barcDefs.loc[barcDefs['Year of Transfer'] == meanDefs['Year'].iloc[i]]),
        len(bayDefs.loc[bayDefs['Year of Transfer'] == meanDefs['Year'].iloc[i]]),
        len(interDefs.loc[interDefs['Year of Transfer'] == meanDefs['Year'].iloc[i]]),
        len(mcDefs.loc[mcDefs['Year of Transfer'] == meanDefs['Year'].iloc[i]]),
        len(psgDefs.loc[psgDefs['Year of Transfer'] == meanDefs['Year'].iloc[i]]),
        len(rmDefs.loc[rmDefs['Year of Transfer'] == meanDefs['Year'].iloc[i]])]).mean()
    
meanDefs['Year'] = meanDefs['Year'].astype(str)

meanGks = pd.DataFrame({
    'Year': [2022, 2023, 2024, 2025, 2026],
    'Mean Number of Inbound Transfer Deals Signed': None
})
for i in range(len(meanGks)):
    meanGks.loc[meanGks.index[i], 'Mean Number of Inbound Transfer Deals Signed'] = pd.Series([
        len(arsGks.loc[arsGks['Year of Transfer'] == meanGks['Year'].iloc[i]]),
        len(barcGks.loc[barcGks['Year of Transfer'] == meanGks['Year'].iloc[i]]),
        len(bayGks.loc[bayGks['Year of Transfer'] == meanGks['Year'].iloc[i]]),
        len(interGks.loc[interGks['Year of Transfer'] == meanGks['Year'].iloc[i]]),
        len(mcGks.loc[mcGks['Year of Transfer'] == meanGks['Year'].iloc[i]]),
        len(psgGks.loc[psgGks['Year of Transfer'] == meanGks['Year'].iloc[i]]),
        len(rmGks.loc[rmGks['Year of Transfer'] == meanGks['Year'].iloc[i]])]).mean()
    
meanGks['Year'] = meanGks['Year'].astype(str)

posMeans = [meanForwards, meanMids, meanDefs, meanGks]
labels2 = ['Forwards', 'Midfielders', 'Defenders', 'Goalkeepers']
ySeries2 = [df.set_index('Year')['Mean Number of Inbound Transfer Deals Signed'] for df in posMeans]
combined = pd.concat(ySeries2, axis=1)
combined.columns = labels2
ax = combined.plot.bar(rot=0, width=0.8, colormap = 'viridis')
for container in ax.containers:
    ax.bar_label(container, fmt='%.2f', fontsize = 'x-small', padding=3)
ax.margins(y=0.15)
plt.title('Mean Number of Inbound Transfer Deals Signed, All Clubs (2022-2026)')
plt.xlabel('Year')
plt.ylabel('Mean Number of Inbound Transfer Deals Signed')
plt.legend(fontsize = 'small')
#plt.show()


#MEDIAN TRANSFER DEALS SIGNED ACROSS YEARS PER CLUB 
arsQuants = [None] * 7
for i in range(len(years)):
    arsQuants[i] = len(arsenal.loc[arsenal['Year of Transfer'] == years[i]])
arsQuants[5] = np.median([arsQuants[i] for i in [0, 1, 2, 3, 4]])
arsQuants[6] = np.mean([arsQuants[i] for i in [0, 1, 2, 3, 4]])
print(arsQuants[5])

barcQuants = [None] * 7
for i in range(len(years)):
    barcQuants[i] = len(barcelona.loc[barcelona['Year of Transfer'] == years[i]])
barcQuants[5] = np.median([barcQuants[i] for i in [0, 1, 2, 3, 4]])
barcQuants[6] = np.mean([barcQuants[i] for i in [0, 1, 2, 3, 4]])
print(barcQuants)

bayQuants = [None] * 7
for i in range(len(years)):
    bayQuants[i] = len(bayern.loc[bayern['Year of Transfer'] == years[i]])
bayQuants[5] = np.median([bayQuants[i] for i in [0, 1, 2, 3, 4]])
bayQuants[6] = np.mean([bayQuants[i] for i in [0, 1, 2, 3, 4]])
print(bayQuants)

interQuants = [None] * 7
for i in range(len(years)):
    interQuants[i] = len(inter.loc[inter['Year of Transfer'] == years[i]])
interQuants[5] = np.median([interQuants[i] for i in [0, 1, 2, 3, 4]])
interQuants[6] = np.mean([interQuants[i] for i in [0, 1, 2, 3, 4]])
print(interQuants)

mcQuants = [None] * 7
for i in range(len(years)):
    mcQuants[i] = len(mc.loc[mc['Year of Transfer'] == years[i]])
mcQuants[5] = np.median([mcQuants[i] for i in [0, 1, 2, 3, 4]])
mcQuants[6] = np.mean([mcQuants[i] for i in [0, 1, 2, 3, 4]])
print(mcQuants)

psgQuants = [None] * 7
for i in range(len(years)):
    psgQuants[i] = len(psg.loc[psg['Year of Transfer'] == years[i]])
psgQuants[5] = np.median([psgQuants[i] for i in [0, 1, 2, 3, 4]])
psgQuants[6] = np.mean([psgQuants[i] for i in [0, 1, 2, 3, 4]])
print(psgQuants)

rmQuants = [None] * 7
for i in range(len(years)):
    rmQuants[i] = len(rm.loc[rm['Year of Transfer'] == years[i]])
rmQuants[5] = np.median([rmQuants[i] for i in [0, 1, 2, 3, 4]])
rmQuants[6] = np.mean([rmQuants[i] for i in [0, 1, 2, 3, 4]])
print(rmQuants)

medianClubData = np.array([
    arsQuants,
    barcQuants,
    bayQuants,
    interQuants,
    mcQuants,
    psgQuants,
    rmQuants
])

rows = elites
cols = ['2022', '2023', '2024', '2025', '2026', 'Median', 'Mean']

fig, ax = plt.subplots()
im = ax.imshow(medianClubData, cmap="YlOrRd")

cbar = ax.figure.colorbar(im, ax=ax)
cbar.ax.set_ylabel("Intensity", rotation=-90, va="bottom")

ax.set_xticks(np.arange(len(cols)), labels=cols)
ax.set_yticks(np.arange(len(rows)), labels=rows)

for i in range(len(rows)):
    for j in range(len(cols)):
        ax.text(j, i, medianClubData[i, j], ha="center", va="center", color="black")

plt.axvline(x=4.5, color='white', linewidth=6)
ax.set_title("Number of Inbound Transfers Deals (2022-2026), Each Club")
fig.tight_layout()
plt.show()