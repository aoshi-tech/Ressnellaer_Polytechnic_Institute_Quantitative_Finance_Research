import pandas as pd
import numpy as np


def findFrequency(word, text):
    counter = 0
    for words in text.split():
        if word == words:
            counter += 1
    return counter

try:
    dfOne = pd.read_csv(
        "Temp/Clusters.csv",
        sep=',',
        header=0,
        comment='#',  # Ignore lines starting with # (optional)
        skip_blank_lines=True,  # CRITICAL: Skips entirely empty rows
        na_values=['', 'N/A', 'NA']  # Good practice: ensures common blank text is read as NaN
    )

    print(f"Data ingested successfully. DataFrame shape: {df.shape}")

    # Display how the blank cells were converted to NaN
    print("\n--- First 5 Rows (NaN values indicate original blank cells) ---")
    print(df.head().to_string())


except FileNotFoundError:
    print("Error: File not found. Please check the file path.")
except Exception as e:
    print(f"An error occurred during CSV parsing: {e}")

text = ""

file_paths = ['FrozenFood Subdocuments.txt', 'BabyFood Subdocuments.txt', 'CannedFood Subdocuments.txt', 'Construction Materials Combined Subdocuments.txt', 'DeliFoods Subdocument.txt',
             'FoodRetailSubdocuments.txt', 'NonResidential Construction Subdocuments.txt', 'OrganicFoods Subdocuments.txt', 'ResidentialConstructions Subdocuments.txt']

for file_path in file_paths:
  with open(file_path, 'r') as file:
          # Read the entire content of the file into the variable 'text_content'
          text_content = file.read()
          print("File read successfully.")

  text += text_content

dfTwo = pd.read_csv('Temp/304x304.csv')
dissimilar_wordList = []

for i in range(len(dfTwo)):
    dissimilar = True
    for j in range(len(dfOne)):
        if not pd.isna(dfOne.iloc[j][0]):
            if dfTwo.iloc[i][0] == dfOne.iloc[j][0]:
                dissimilar = False
    if dissimilar:
        dissimilar_wordList.append(dfTwo.iloc[i][0])

dissimilarFrequencies = []
for i in dissimilar_wordList:
    dissimilarFrequencies.append([i,findFrequency(i, text)])
print(dissimilarFrequencies)
df = pd.DataFrame(dissimilarFrequencies)
df.to_csv('dissimilarFrequencies.csv', index = False, header = False, sep = ',')
'''
text = text.lower()
print(len(text))
compiledFrequencies = []

for i in range(len(df)):
    f, tempCount = 0, 0
    while not pd.isna(df.iloc[i][f]):
        tempCount += findFrequency(df.iloc[i][f], text)
        f += 1
    compiledFrequencies.append([df.iloc[i][0], tempCount])
print(compiledFrequencies)

df = pd.DataFrame(compiledFrequencies)
df.to_csv('compiledFrequencies.csv', index=False, header=True, sep = ',')
'''