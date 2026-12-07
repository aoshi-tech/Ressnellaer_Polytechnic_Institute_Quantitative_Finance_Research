import pandas as pd
import csv

df = pd.read_csv("Temp/304x304.csv")
turningArray = []
tempArray = []
print(df)
print(tempArray)
print(df.columns)
s = False

for column in range(1,304):
    print('Booting up...')
    tempArray = [df.columns[column]]
    for f in range(0,303):
        if 0.6 < df.iloc[f][column] < 0.99:
            tempArray.append(df.iloc[f][0])
            print(df.iloc[f][0])
    if len(tempArray) > 1:
        turningArray.append(tempArray)

print(turningArray)

with open('../../../OneDrive/Documents/Arin/Circularity/primaryCluster.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerows(turningArray)
