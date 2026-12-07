import heapq
from collections import Counter
import PyPDF2
import pandas as pd
import matplotlib.pyplot as plt
import nltk
from nltk.corpus import stopwords

from nltk.tokenize import word_tokenize


def wordsThroughoutDoc(name, word, text):
    count = 0
    for a in text:
        if word in a:
            count += 1
    #print(f"{count} occurences of {word} in {name}")
    return count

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

frequentWords = ['sustain', 'eco-friendly', 'conservation', 'biodiversity', 'environment', ##environment words
                 'efficiency', 'optimization', 'streamlining', 'productivity', 'automation'] ## efficiency words

allFoodSubsectors = [babyFoodDocuments, cannedFoodDocuments, deliFoodDocuments, foodRetailDocuments, frozenFoodDocuments, organicFoodDocuments]



for Subsector in allFoodSubsectors:
    x = []
    y = []
    for document in Subsector:
        total_text = ''
        if 'March' in document:
            xVals = int(document[-8:-4]) + 0.5
        elif 'Feb' in document:
            xVals = int(document[-8:-4]) + 0.5
        else:
            xVals = int(document[-8:-4])

        pdf_file = open(document, 'rb')
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        num_pages = len(pdf_reader.pages)
        # print(f"Number of pages: {num_pages}")

        for page_num in range(num_pages):
            page = pdf_reader.pages[page_num]
            page_text = page.extract_text()
            total_text += page_text

        ef_count = 0
        ev_count = 0
        words = total_text.split()
        title = document[:-8]
        x.append(xVals)
        y.append(wordsThroughoutDoc(document, 'distribution', words))
    plt.plot(x, y)
    plt.xlabel("years")
    plt.ylabel("frequency")
    plt.title(f"distribution frequency in {title}")
    plt.show()



'''
for f in frequentWords:
    xVals = 0
    x = []
    y = []
    for document in deliFoodDocuments:
        total_text = ''
        xVals = int(document[-8:-4])

        pdf_file = open(document, 'rb')
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        num_pages = len(pdf_reader.pages)
        #print(f"Number of pages: {num_pages}")

        for page_num in range(num_pages):
            page = pdf_reader.pages[page_num]
            page_text = page.extract_text()
            total_text += page_text

        ef_count = 0
        ev_count = 0
        words = total_text.split()

        x.append(xVals)
        y.append(wordsThroughoutDoc(document, f, words))

    plt.plot(x,y)
    plt.xlabel("years")
    plt.ylabel("frequency")
    plt.title(f"{f} frequency")
    plt.show()
'''