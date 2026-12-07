import PyPDF2
import pandas as pd
from getWords import getFrequency
from getWords import checkDupes

ConstructionAndEngineering = ['ConstructionAndEngineeringSept2012.pdf', 'ConstructionAndEngineering2012.pdf', 'ConstructionAndEngineering2013.pdf']
ConstructionMaterials = ['ConstructionMaterials2013.pdf', 'ConstructionMaterials2014.pdf', 'ConstructionMaterials2015.pdf',
                         'ConstructionMaterials2016.pdf', 'ConstructionMaterials2017.pdf', 'ConstructionMaterials2022.pdf']

FinalConstructionMaterials = ConstructionAndEngineering + ConstructionMaterials

df = pd.read_csv('ConstructionFiles/Final_Dict.csv')
allTheText = ''
allDictWords = []
for i in range(len(df)):
    allDictWords.append(df.iloc[i]['word'])

output = {
    '2011': [],
    '2011 frequency': [],
    '2012': [],
    '2012 frequency': [],
    '2013': [],
    '2013 frequency': [],
    '2013(2)': [],
    '2013(2) frequency': [],
    '2014': [],
    '2014 frequency': [],
    '2015': [],
    '2015 frequency': [],
    '2016': [],
    '2016 frequency': [],
    '2017': [],
    '2017 frequency': [],
    '2022': [],
    '2022 frequency': [],
}

#for Subsector in allFoodSubsectors:
for document in FinalConstructionMaterials:
    allTheText = ""
    pdf_file = open(document, 'rb')
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    num_pages = len(pdf_reader.pages)
    # print(f"Number of pages: {num_pages}")

    for page_num in range(num_pages):
        page = pdf_reader.pages[page_num]
        page_text = page.extract_text()
        allTheText += page_text
    if 'Sept' in document:
        key = '2011'
    elif 's2013' in document:
        key = '2013(2)'
    else:
        key = document[-8:-4]

    l = True
    for i in range(len(allDictWords)):
        DictWord = allDictWords[i]
        output[key].append(DictWord)
        output[f'{key} frequency'].append(getFrequency(DictWord, allTheText))

'''

print(output)
for key in output:
    if 'frequency' in key:
        for i in range(len(output[key])):
            if i == 0:
                i = 1
            if output[key][i] == :

'''


for key in output:
    count = 0
    if 'frequency' not in key:
        for word in output[key]:
            a = checkDupes(word, output, key, count)
            b = output[f'{key} frequency'][count]
            output[f'{key} frequency'][count] = (abs(int(b) - (
                        int(a) - int(b))))
            count = count + 1

Raw_Frequency = pd.DataFrame(output)
Raw_Frequency.to_csv('Raw_Frequency.csv', index=False)
print(df)
