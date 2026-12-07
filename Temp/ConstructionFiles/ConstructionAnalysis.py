import heapq
from collections import Counter
import PyPDF2
import pandas as pd
import matplotlib.pyplot as plt
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem.wordnet import WordNetLemmatizer
#nltk.download('averaged_perceptron_tagger_eng')
#nltk.download('maxent_ne_chunker')

ConstructionMaterials = ['ConstructionAndEngineering2012.pdf', 'ConstructionAndEngineering2013.pdf', 'ConstructionAndEngineeringSept2012.pdf',
                        'ConstructionMaterials2013,pdf', 'ConstructionMaterials2014.pdf', 'ConstructionMaterials2015.pdf',
                         'ConstructionMaterials2016.pdf', 'ConstructionMaterials2017.pdf', 'ConstructionMaterials2022.pdf']
NonResidentialConstruction = ['NonResidentialConstruction2018.pdf', 'NonResidentialConstruction2019.pdf', ]
ResidentialConstruction = ['ResidentialConstruction2016.pdf', 'ResidentialConstruction2017.pdf', 'ResidentialConstruction2018.pdf',
                           'ResidentialConstruction2019.pdf', 'ResidentialConstruction2021.pdf', 'ResidentialConstruction2022.pdf',
                           'ResidentialConstruction2023.pdf']

ResidentialSubsectors = [ConstructionMaterials, NonResidentialConstruction, ResidentialConstruction]

allTheText = ""
report_stats = []
for Subsector in ResidentialSubsectors:
    for document in Subsector:
        pdf_file = open(document, 'rb')
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        num_pages = len(pdf_reader.pages)
        # print(f"Number of pages: {num_pages}")

        for page_num in range(num_pages):
            page = pdf_reader.pages[page_num]
            page_text = page.extract_text()
            allTheText += page_text

lower_text = allTheText.lower()
text = word_tokenize(lower_text)
lemmatized = [WordNetLemmatizer().lemmatize(w) for w in text and len(w) > 2]

report_stats.append({
    "filename":  filename,
    "original_word_count": len(text),
    "lemma_word_count": len(lemmatized)
})