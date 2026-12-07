import pandas as pd

df = pd.read_csv('wordClusters.csv')
nonDupes = []
a = True

for i in range(len(df)):
    a = True
    for j in range(i + 1,len(df)):
        if df.iloc[i]['Words'] == df.iloc[j]['Words']:
            a = False
    if a:
        nonDupes.append(df.iloc[i]['Words'])

print(nonDupes)