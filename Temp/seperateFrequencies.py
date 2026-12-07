from nltk.tokenize import word_tokenize  # Tokenizes text into words
import pandas as pd
import pypdf
import os
from nltk.util import ngrams

babyFoodDocuments = ['BabyFood2013.pdf', 'BabyFoodMarch2013.pdf', 'BabyFood2014.pdf']

cannedFoodDocuments = ['CannedFood2013.pdf', 'CannedFoodFeb2013.pdf', 'CannedFood2014.pdf']

deliFoodDocuments = ['DeliFood2013.pdf', 'DeliFoodFeb2013.pdf', 'DeliFood2014.pdf']

foodRetailDocuments = ['FoodRetail2012.pdf', 'FoodRetail2013.pdf', 'FoodRetailFeb2014.pdf',
                       'FoodRetail2015.pdf', 'FoodRetail2018.pdf', 'FoodRetail2020.pdf',
                       'FoodRetail2021.pdf', 'FoodRetailFeb2021.pdf', 'FoodRetail2023.pdf']

frozenFoodDocuments = ['FrozenFood2013.pdf', 'FrozenFoodMarch2013.pdf', 'FrozenFood2014.pdf',
                       'FrozenFood2015.pdf']

organicFoodDocuments = ['OrganicFood2012.pdf', 'OrganicFood2014.pdf', 'OrganicFood2015.pdf',
                        'OrganicFood2016.pdf', 'OrganicFood2017.pdf', 'OrganicFood2018.pdf',
                        'OrganicFood2019.pdf', 'OrganicFood2020.pdf', 'OrganicFood2022.pdf']


allFoodSubsectors = [babyFoodDocuments, cannedFoodDocuments, deliFoodDocuments, foodRetailDocuments, frozenFoodDocuments, organicFoodDocuments]

ConstructionAndEngineering = ['ConstructionAndEngineering2012.pdf', 'ConstructionAndEngineering2013.pdf', 'ConstructionAndEngineeringSept2012.pdf']
ConstructionMaterials = ['ConstructionMaterials2013.pdf', 'ConstructionMaterials2014.pdf', 'ConstructionMaterials2015.pdf',
                         'ConstructionMaterials2016.pdf', 'ConstructionMaterials2017.pdf', 'ConstructionMaterials2022.pdf']
NonResidentialConstruction = ['NonResidentialConstruction2018.pdf', 'NonResidentialConstruction2019.pdf', ]
ResidentialConstruction = ['ResidentialConstruction2016.pdf', 'ResidentialConstruction2017.pdf', 'ResidentialConstruction2018.pdf',
                           'ResidentialConstruction2019.pdf', 'ResidentialConstruction2021.pdf', 'ResidentialConstruction2022.pdf',
                           'ResidentialConstruction2023.pdf']

combinedConstructionMaterials = ConstructionAndEngineering + ConstructionMaterials

allResidentialSubsectors = [combinedConstructionMaterials, NonResidentialConstruction, ResidentialConstruction]

foodAndResidentialSubsectors = [allFoodSubsectors, allResidentialSubsectors]

def getFrequency(word, text):
    counter = 0
    for words in text.split():
        if word in words:
            counter += 1
    return counter


def readDoc(pdf_file_path: str) -> str:
    if not os.path.exists(pdf_file_path):
        return f"Error: File not found at path: {pdf_file_path}"

    text_content = []

    try:
        # 1. Open the PDF file in binary read mode ('rb')
        with open(pdf_file_path, 'rb') as file:

            # 2. Create a PdfReader object
            reader = pypdf.PdfReader(file)

            # Handle encrypted files
            if reader.is_encrypted:
                # You can try reader.decrypt("password") here if you have a known password
                return f"Error: PDF is encrypted and cannot be read without a password."

            # 3. Iterate through all pages and extract text
            for page in reader.pages:
                # ENHANCEMENT: Use 'sort_text=True' to improve the reading order
                # of text, especially in multi-column or complex layouts.
                page_text = page.extract_text(sort_text=True)

                # Use 'or ""' to ensure we don't append None if a page is empty
                text_content.append(page_text or "")

    except Exception as e:
        # Catch unexpected errors (e.g., file corruption, permissions)
        return f"An unexpected error occurred while reading the PDF: {e}"

    # 4. Join all extracted page text into a single string, separated by newlines
    return "\n".join(text_content).strip()


try:
    dfOne = pd.read_csv(
        "Clusters.csv",
        sep=',',
        header=0,
        comment='#',  # Ignore lines starting with # (optional)
        skip_blank_lines=True,  # CRITICAL: Skips entirely empty rows
        na_values=['', 'N/A', 'NA']  # Good practice: ensures common blank text is read as NaN
    )
except FileNotFoundError:
    print("Error: File not found. Please check the file path.")
except Exception as e:
    print(f"An error occurred during CSV parsing: {e}")

dfTwo = pd.read_csv('304x304.csv')
dissimilar_wordList = []

for i in range(len(dfTwo)):
    dissimilar = True
    for j in range(len(dfOne)):
        if not pd.isna(dfOne.iloc[j][0]):
            if dfTwo.iloc[i][0] == dfOne.iloc[j][0]:
                dissimilar = False
    if dissimilar:
        dissimilar_wordList.append(dfTwo.iloc[i][0])

dfThree = pd.read_csv('ReducedAttributes_FirstCut - ReducedAttributes_FirstCut.csv')

documentAttributes = []
f = 0

isValid = False
for Sector in foodAndResidentialSubsectors:
    for Subsector in Sector:
        for document in Subsector:
            length = 0
            print(document)
            text = readDoc(document)
            try:
                documentAttributes[0].append('Word')
                documentAttributes[0].append(document[:-4])
            except:
                documentAttributes.append(['Word', document[:-4]])
            for i in range(len(dfOne)):
                f, tempCount, isValid = 0, 0, False
                for word in range(len(dfThree)):
                    if dfOne.iloc[i][0] == dfThree.iloc[word][0]:
                        isValid = True
                        break
                if isValid:
                    while not pd.isna(dfOne.iloc[i][f]):
                        tempCount += getFrequency(dfOne.iloc[i][f], text)
                        if dfOne.iloc[i][0] == 'according':
                            print('1')
                            print(dfOne.iloc[i][f])
                            print(getFrequency(dfOne.iloc[i][f], text))
                            print(tempCount)
                        f += 1
                    try:
                        documentAttributes[length+1].append(dfOne.iloc[i][0])
                        documentAttributes[length+1].append(tempCount)
                    except Exception as e:
                        documentAttributes.append([dfOne.iloc[i][0], tempCount])
                    length += 1

            for f in range(len(dissimilar_wordList)):
                isValid = False
                for word in range(len(dfThree)):
                    if dissimilar_wordList[f] == dfThree.iloc[word][0]:
                        isValid = True
                        break
                if isValid:
                    try:
                        documentAttributes[f+1+length].append(dissimilar_wordList[f])
                        documentAttributes[f+1+length].append(getFrequency(dissimilar_wordList[f], text))
                    except Exception as e:
                        documentAttributes.append([dissimilar_wordList[f], getFrequency(dissimilar_wordList[f], text)])

                else:
                    length -= 1
            print('-NextDoc-')
print(documentAttributes)
pd.DataFrame(documentAttributes).to_csv('documentAttributes.csv', header = True, index=False)
