import pandas as pd
import seaborn as sns
#import duckdb
import matplotlib.pyplot as plt
import numpy as np
import statistics

eliteStats = pd.read_csv("/Users/ShivaniAnand/Downloads/eliteStatsUSDFinalREAL.csv")
eliteStats = eliteStats.rename(columns = {'Position (Primary)': 'Position'})

elites = ['Arsenal', 'Barcelona', 'Bayern Munich', 'Inter Milan', 'Manchester City', 'Paris Saint-Germain', 'Real Madrid']

#ALL CLUBS: MEDIAN TRANSFER QUANTITIES BY POSITION BY YEAR
forwards = eliteStats[eliteStats['Position'] == 'Forward']
mids = eliteStats[eliteStats['Position'] == 'Midfielder']
defs = eliteStats[eliteStats['Position'] == 'Defender']
gks = eliteStats[eliteStats['Position'] == 'Goalkeeper']

arsForwards = forwards[forwards['Club'] == 'Arsenal']
barcForwards = forwards[forwards['Club'] == 'Barcelona']
bayForwards = forwards[forwards['Club'] == 'Bayern Munich']
interForwards = forwards[forwards['Club'] == 'Inter Milan']
mcForwards = forwards[forwards['Club'] == 'Manchester City']
psgForwards = forwards[forwards['Club'] == 'Paris Saint-Germain']
rmForwards = forwards[forwards['Club'] == 'Real Madrid']

arsMids = mids[mids['Club'] == 'Arsenal']
barcMids = mids[mids['Club'] == 'Barcelona']
bayMids = mids[mids['Club'] == 'Bayern Munich']
interMids = mids[mids['Club'] == 'Inter Milan']
mcMids = mids[mids['Club'] == 'Manchester City']
psgMids = mids[mids['Club'] == 'Paris Saint-Germain']
rmMids = mids[mids['Club'] == 'Real Madrid']

arsDefs = defs[defs['Club'] == 'Arsenal']
barcDefs = defs[defs['Club'] == 'Barcelona']
bayDefs = defs[defs['Club'] == 'Bayern Munich']
interDefs = defs[defs['Club'] == 'Inter Milan']
mcDefs = defs[defs['Club'] == 'Manchester City']
psgDefs = defs[defs['Club'] == 'Paris Saint-Germain']
rmDefs = defs[defs['Club'] == 'Real Madrid']

arsGks = gks[gks['Club'] == 'Arsenal']
barcGks = gks[gks['Club'] == 'Barcelona']
bayGks = gks[gks['Club'] == 'Bayern Munich']
interGks = gks[gks['Club'] == 'Inter Milan']
mcGks = gks[gks['Club'] == 'Manchester City']
psgGks = gks[gks['Club'] == 'Paris Saint-Germain']
rmGks = gks[gks['Club'] == 'Real Madrid']

medianForwards = pd.DataFrame({
    'Year': [2022, 2023, 2024, 2025, 2026],
    'Median Number of Inbound Transfer Deals Signed': None
})
for i in range(len(medianForwards)):
    medianForwards['Median Number of Inbound Transfer Deals Signed'].iloc[i] = np.median([
        len(arsForwards[arsForwards['Year of Transfer'] == medianForwards['Year'].iloc[i]]),
        len(barcForwards[barcForwards['Year of Transfer'] == medianForwards['Year'].iloc[i]]),
        len(bayForwards[bayForwards['Year of Transfer'] == medianForwards['Year'].iloc[i]]),
        len(interForwards[interForwards['Year of Transfer'] == medianForwards['Year'].iloc[i]]),
        len(mcForwards[mcForwards['Year of Transfer'] == medianForwards['Year'].iloc[i]]),
        len(psgForwards[psgForwards['Year of Transfer'] == medianForwards['Year'].iloc[i]]),
        len(rmForwards[rmForwards['Year of Transfer'] == medianForwards['Year'].iloc[i]])
    ])
medianForwards['Year'] = medianForwards['Year'].astype(str)
medianForwards['Median Number of Inbound Transfer Deals Signed'] = medianForwards['Median Number of Inbound Transfer Deals Signed'].astype(int)

medianMids = pd.DataFrame({
    'Year': [2022, 2023, 2024, 2025, 2026],
    'Median Number of Inbound Transfer Deals Signed': None
})
for i in range(len(medianMids)):
    medianMids['Median Number of Inbound Transfer Deals Signed'].iloc[i] = np.median([
        len(arsMids[arsMids['Year of Transfer'] == medianMids['Year'].iloc[i]]),
        len(barcMids[barcMids['Year of Transfer'] == medianMids['Year'].iloc[i]]),
        len(bayMids[bayMids['Year of Transfer'] == medianMids['Year'].iloc[i]]),
        len(interMids[interMids['Year of Transfer'] == medianMids['Year'].iloc[i]]),
        len(mcMids[mcMids['Year of Transfer'] == medianMids['Year'].iloc[i]]),
        len(psgMids[psgMids['Year of Transfer'] == medianMids['Year'].iloc[i]]),
        len(rmMids[rmMids['Year of Transfer'] == medianMids['Year'].iloc[i]])
    ])
medianMids['Year'] = medianMids['Year'].astype(str)
medianMids['Median Number of Inbound Transfer Deals Signed'] = medianMids['Median Number of Inbound Transfer Deals Signed'].astype(int)

medianDefs = pd.DataFrame({
    'Year': [2022, 2023, 2024, 2025, 2026],
    'Median Number of Inbound Transfer Deals Signed': None
})
for i in range(len(medianDefs)):
    medianDefs['Median Number of Inbound Transfer Deals Signed'].iloc[i] = np.median([
        len(arsDefs[arsDefs['Year of Transfer'] == medianDefs['Year'].iloc[i]]),
        len(barcDefs[barcDefs['Year of Transfer'] == medianDefs['Year'].iloc[i]]),
        len(bayDefs[bayDefs['Year of Transfer'] == medianDefs['Year'].iloc[i]]),
        len(interDefs[interDefs['Year of Transfer'] == medianDefs['Year'].iloc[i]]),
        len(mcDefs[mcDefs['Year of Transfer'] == medianDefs['Year'].iloc[i]]),
        len(psgDefs[psgDefs['Year of Transfer'] == medianDefs['Year'].iloc[i]]),
        len(rmDefs[rmDefs['Year of Transfer'] == medianDefs['Year'].iloc[i]])
    ])
medianDefs['Year'] = medianDefs['Year'].astype(str)
medianDefs['Median Number of Inbound Transfer Deals Signed'] = medianDefs['Median Number of Inbound Transfer Deals Signed'].astype(int)

medianGks = pd.DataFrame({
    'Year': [2022, 2023, 2024, 2025, 2026],
    'Median Number of Inbound Transfer Deals Signed': None
})
for i in range(len(medianGks)):
    medianGks['Median Number of Inbound Transfer Deals Signed'].iloc[i] = np.median([
        len(arsGks[arsGks['Year of Transfer'] == medianGks['Year'].iloc[i]]),
        len(barcGks[barcGks['Year of Transfer'] == medianGks['Year'].iloc[i]]),
        len(bayGks[bayGks['Year of Transfer'] == medianGks['Year'].iloc[i]]),
        len(interGks[interGks['Year of Transfer'] == medianGks['Year'].iloc[i]]),
        len(mcGks[mcGks['Year of Transfer'] == medianGks['Year'].iloc[i]]),
        len(psgGks[psgGks['Year of Transfer'] == medianGks['Year'].iloc[i]]),
        len(rmGks[rmGks['Year of Transfer'] == medianGks['Year'].iloc[i]])
    ])
medianGks['Year'] = medianGks['Year'].astype(str)
medianGks['Median Number of Inbound Transfer Deals Signed'] = medianGks['Median Number of Inbound Transfer Deals Signed'].astype(int)


posMedians = [medianForwards, medianMids, medianDefs, medianGks]
labels = ['Forwards', 'Midfielders', 'Defenders', 'Goalkeepers']
ySeries = [df.set_index('Year')['Median Number of Inbound Transfer Deals Signed'] for df in posMedians]
combined = pd.concat(ySeries, axis=1)
combined.columns = labels
combined.plot.bar(rot=0, width=0.8)
plt.legend()
plt.show()


#ALL CLUBS: MEAN TRANSFER QUANTITIES BY POSITION BY YEAR
plt.clf()
meanForwards = pd.DataFrame({
    'Year': [2022, 2023, 2024, 2025, 2026],
    'Mean Number of Inbound Transfer Deals Signed': None
})
for i in range(len(meanForwards)):
    meanForwards['Mean Number of Inbound Transfer Deals Signed'].iloc[i] = pd.Series([
        len(arsForwards[arsForwards['Year of Transfer'] == meanForwards['Year'].iloc[i]]),
        len(barcForwards[barcForwards['Year of Transfer'] == meanForwards['Year'].iloc[i]]),
        len(bayForwards[bayForwards['Year of Transfer'] == meanForwards['Year'].iloc[i]]),
        len(interForwards[interForwards['Year of Transfer'] == meanForwards['Year'].iloc[i]]),
        len(mcForwards[mcForwards['Year of Transfer'] == meanForwards['Year'].iloc[i]]),
        len(psgForwards[psgForwards['Year of Transfer'] == meanForwards['Year'].iloc[i]]),
        len(rmForwards[rmForwards['Year of Transfer'] == meanForwards['Year'].iloc[i]])]).mean()
        
meanForwards['Year'] = meanForwards['Year'].astype(str)
meanForwards['Mean Number of Inbound Transfer Deals Signed'] = meanForwards['Mean Number of Inbound Transfer Deals Signed'].astype(int)

meanMids = pd.DataFrame({
    'Year': [2022, 2023, 2024, 2025, 2026],
    'Mean Number of Inbound Transfer Deals Signed': None
})
for i in range(len(meanMids)):
    meanMids['Mean Number of Inbound Transfer Deals Signed'].iloc[i] = pd.Series([
        len(arsMids[arsMids['Year of Transfer'] == meanMids['Year'].iloc[i]]),
        len(barcMids[barcMids['Year of Transfer'] == meanMids['Year'].iloc[i]]),
        len(bayMids[bayMids['Year of Transfer'] == meanMids['Year'].iloc[i]]),
        len(interMids[interMids['Year of Transfer'] == meanMids['Year'].iloc[i]]),
        len(mcMids[mcMids['Year of Transfer'] == meanMids['Year'].iloc[i]]),
        len(psgMids[psgMids['Year of Transfer'] == meanMids['Year'].iloc[i]]),
        len(rmMids[rmMids['Year of Transfer'] == meanMids['Year'].iloc[i]])]).mean()
    
meanMids['Year'] = meanMids['Year'].astype(str)
meanMids['Mean Number of Inbound Transfer Deals Signed'] = meanMids['Mean Number of Inbound Transfer Deals Signed'].astype(int)

meanDefs = pd.DataFrame({
    'Year': [2022, 2023, 2024, 2025, 2026],
    'Mean Number of Inbound Transfer Deals Signed': None
})
for i in range(len(meanDefs)):
    meanDefs['Mean Number of Inbound Transfer Deals Signed'].iloc[i] = pd.Series([
        len(arsDefs[arsDefs['Year of Transfer'] == meanDefs['Year'].iloc[i]]),
        len(barcDefs[barcDefs['Year of Transfer'] == meanDefs['Year'].iloc[i]]),
        len(bayDefs[bayDefs['Year of Transfer'] == meanDefs['Year'].iloc[i]]),
        len(interDefs[interDefs['Year of Transfer'] == meanDefs['Year'].iloc[i]]),
        len(mcDefs[mcDefs['Year of Transfer'] == meanForwards['Year'].iloc[i]]),
        len(psgForwards[psgForwards['Year of Transfer'] == meanForwards['Year'].iloc[i]]),
        len(rmForwards[rmForwards['Year of Transfer'] == meanForwards['Year'].iloc[i]])]).mean()
    
meanDefs['Year'] = meanDefs['Year'].astype(str)
meanDefs['Mean Number of Inbound Transfer Deals Signed'] = meanDefs['Mean Number of Inbound Transfer Deals Signed'].astype(int)

meanGks = pd.DataFrame({
    'Year': [2022, 2023, 2024, 2025, 2026],
    'Mean Number of Inbound Transfer Deals Signed': None
})
for i in range(len(meanGks)):
    meanGks['Mean Number of Inbound Transfer Deals Signed'].iloc[i] = pd.Series([
        len(arsGks[arsGks['Year of Transfer'] == meanGks['Year'].iloc[i]]),
        len(barcGks[barcGks['Year of Transfer'] == meanGks['Year'].iloc[i]]),
        len(bayGks[bayGks['Year of Transfer'] == meanGks['Year'].iloc[i]]),
        len(interGks[interGks['Year of Transfer'] == meanGks['Year'].iloc[i]]),
        len(mcGks[mcGks['Year of Transfer'] == meanGks['Year'].iloc[i]]),
        len(psgGks[psgGks['Year of Transfer'] == meanGks['Year'].iloc[i]]),
        len(rmGks[rmGks['Year of Transfer'] == meanGks['Year'].iloc[i]])]).mean()
    
meanGks['Year'] = meanGks['Year'].astype(str)
meanGks['Mean Number of Inbound Transfer Deals Signed'] = meanGks['Mean Number of Inbound Transfer Deals Signed'].astype(int)


posMeans = [meanForwards, meanMids, meanDefs, meanGks]
labels2 = ['Forwards', 'Midfielders', 'Defenders', 'Goalkeepers']
ySeries2 = [df.set_index('Year')['Mean Number of Inbound Transfer Deals Signed'] for df in posMeans]
combined = pd.concat(ySeries2, axis=1)
combined.columns = labels2
combined.plot.bar(rot=0, width=0.8)
plt.title('Mean Number of Inbound Transfer Deals Signed, All Clubs (2022-2026)')
plt.legend()
plt.show()