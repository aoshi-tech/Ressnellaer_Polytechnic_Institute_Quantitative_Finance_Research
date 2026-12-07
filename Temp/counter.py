from getWords import readDoc
import pandas as pd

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


allFoodSubsectors = [babyFoodDocuments, cannedFoodDocuments, deliFoodDocuments, frozenFoodDocuments, organicFoodDocuments]

ConstructionAndEngineering = ['ConstructionAndEngineering2012.pdf', 'ConstructionAndEngineering2013.pdf', 'ConstructionAndEngineeringSept2012.pdf']
ConstructionMaterials = ['ConstructionMaterials2013.pdf', 'ConstructionMaterials2014.pdf', 'ConstructionMaterials2015.pdf',
                         'ConstructionMaterials2016.pdf', 'ConstructionMaterials2017.pdf', 'ConstructionMaterials2022.pdf']
NonResidentialConstruction = ['NonResidentialConstruction2018.pdf', 'NonResidentialConstruction2019.pdf', ]
ResidentialConstruction = ['ResidentialConstruction2016.pdf', 'ResidentialConstruction2017.pdf', 'ResidentialConstruction2018.pdf',
                           'ResidentialConstruction2019.pdf', 'ResidentialConstruction2021.pdf', 'ResidentialConstruction2022.pdf',
                           'ResidentialConstruction2023.pdf']

combinedConstructionMaterials = ConstructionAndEngineering + ConstructionMaterials

#allResidentialSubsectors = [combinedConstructionMaterials, NonResidentialConstruction, ResidentialConstruction]
allResidentialSubsectors = [NonResidentialConstruction, ResidentialConstruction]

df = pd.read_csv('MegaXL.csv')

'''

for Subsector in allResidentialSubsectors:
    for doc in Subsector:
        addText = ''
        t = ""
        for i in doc:
            if i.isalpha():
                t = t+i
            else:
                break
        a = f'{t}s Subdocument for '
        if 'g2013' in doc:
            name = f'{a} 2013(2)'
        elif 'Sept' in doc:
            name = f'{a} 2011'
        else:
            name = f'{a} {doc[-8:-4]}'

        text = readDoc(doc)
        split_text = text.split()
        temp = ''
        boo = False
        for word in split_text:
            temp = temp + ' ' + word

            for i in range(len(df)):
                if df.iloc[i]['Words'] in word:
                    boo = True

            if '.' in word:
                if boo:
                    addText = addText + ' ' + temp
                temp = ''
                boo = False
        with open(f"{name}.txt", "wt") as f:
            f.write(addText)
            f.close()
'''


for Subsector in allFoodSubsectors:
    for doc in Subsector:
        addText = ''
        t = ""
        for i in doc:
            if i.isalpha():
                t = t + i
            else:
                break
        a = f'{t}s Subdocument for '
        if 'Feb2021' in doc:
            name = f'{a} 2022'
        else:
            name = f'{a} {doc[-8:-4]}'

        text = readDoc(doc)
        split_text = text.split()
        temp = ''
        boo = False
        for word in split_text:
            temp = temp + ' ' + word

            for i in range(len(df)):
                if df.iloc[i]['Words'] in word:
                    boo = True

            if '.' in word:
                if boo:
                    addText = addText + ' ' + temp
                temp = ''
                boo = False
        with open(f"{name}.txt", "wt") as f:
            f.write(addText)
            f.close()
