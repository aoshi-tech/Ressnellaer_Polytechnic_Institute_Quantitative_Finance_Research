from nltk.tokenize import word_tokenize  # Tokenizes text into words
from nltk.collocations import BigramCollocationFinder, TrigramCollocationFinder
from nltk.metrics import BigramAssocMeasures, TrigramAssocMeasures
from nltk.util import ngrams
from collections import Counter
import nltk
import heapq
import PyPDF2
import pandas as pd
import matplotlib.pyplot as plt
from nltk.corpus import stopwords
from nltk.stem.wordnet import WordNetLemmatizer
#nltk.download('averaged_perceptron_tagger_eng')
#nltk.download('maxent_ne_chunker')

def is_number_like(s):
    # Important: Ensure you handle potential leading/trailing spaces if your tokens might have them
    s_cleaned = s.strip().replace(',', '')
    try:
        float(s_cleaned)
        return True
    except ValueError:
        return False

def create_ngrams(text_string, n):
    # Step 1: Tokenize the string into words
    words = word_tokenize(text_string.lower()) # Convert to lowercase for consistency
    lemmatized = [WordNetLemmatizer().lemmatize(w) for w in words]
    temp = []
    for wor in lemmatized:
        if (len(wor) > 2):
            temp.append(wor)
    temp2 = []
    for wo in temp:
        if is_number_like(wo):
            z = 1
        else:
            temp2.append(wo)
    temp3 = []
    for w in temp2:
        s = False
        for i in w:
            if i != '.':
                s = True
        if s:
            temp3.append(w)

    lemmatized = temp3
    english_stopwords = set(stopwords.words('english'))
    my_stopwords = {'africa', 'ukraine', 'foods', 'cost', 'corporation', 'belgium', 'arabia',
                     'billion', 'spain', 'profit', 'saudi', 'may', 'brazil', 'pakistan',
                     'report', 'mexico', 'china', 'singapore', 'inc.', '0072', 'produc',
                     'vice', 'photocopied', 'marketline', 'russia', 'chile', 'name',
                     'malaysia', 'marketlin', 'japan', 'board', 'india', 'driver', 'across',
                     'wholesale', 'usa', 'australia', 'million', 'www', 'iran', 'licensed',
                     'states', 'israel', 'norway', 'germany', 'tocopied', 'nigeria',
                     'president', 'thailand', 'also', 'frozen', 'walmart', 'pho', 'vietnam',
                     'baby', 'america', 'organic', 'austria', 'greece', 'korea',
                     '................................', 'nestle', 'three', 'officer',
                     'deli', 'czech', 'management', 'ha', 'sweden', 'egypt', 'com', 'senior',
                     'argentina', 'costco', 'chief', 'netherlands', 'indonesia', 'executive',
                     'copyright', 'kroger', 'wa', 'table', 'italy', 'bangladesh',
                     'switzerland', 'food', 'denmark', 'however', 'cagr', 'philippines',
                     'turkey', 'colombia', 'france', 'canada', 'united', 'canned', 'romania',
                     'profil', 'poland', 'director', 'rate', '2010', '2011', '2012', '2013',
                     '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022',
                     '2023', '2024', '2025'}

    fullStopwords = my_stopwords.union(english_stopwords)
    cleaned_text = [t for t in lemmatized if t not in fullStopwords]
    # Step 2: Generate N-grams from the word tokens
    n_grams = list(ngrams(cleaned_text, n))

    return n_grams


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

allResidentialSubsectors = [ConstructionAndEngineering, ConstructionMaterials, NonResidentialConstruction, ResidentialConstruction]

allTheText = ""
#for Subsector in allFoodSubsectors:
for document in deliFoodDocuments:
    pdf_file = open(document, 'rb')
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    num_pages = len(pdf_reader.pages)
    # print(f"Number of pages: {num_pages}")

    for page_num in range(num_pages):
        page = pdf_reader.pages[page_num]
        page_text = page.extract_text()
        allTheText += page_text

bigrams = create_ngrams(allTheText, 3)
print(bigrams)

count = 0
for bigram in bigrams:
    if bigram == ('market', 'value'):
        count += 1
print(count)
'''
print(text)

tokens = [word.lower() for word in word_tokenize(text) if word.isalpha()]

unigrams = tokens
bigrams = list(ngrams(tokens, 2))
trigrams = list(ngrams(tokens, 3))

unigram_freq = Counter(unigrams)
bigram_freq = Counter(bigrams)
trigram_freq = Counter(trigrams)

print(unigram_freq)
print(bigram_freq)
print(trigram_freq)

bigram_finder = BigramCollocationFinder.from_words(tokens)
bigram_finder.apply_freq_filter(2)  # Filter low-frequency noise
top_bigrams_pmi = bigram_finder.nbest(BigramAssocMeasures.pmi, 10)

trigram_finder = TrigramCollocationFinder.from_words(tokens)
trigram_finder.apply_freq_filter(2)
top_trigrams_pmi = trigram_finder.nbest(TrigramAssocMeasures.pmi, 10)

print(top_bigrams_pmi)
print(top_trigrams_pmi)


# Unigrams (N=1)
unigrams = create_ngrams(text, 1)
print("Unigrams (N=1):")
for gram in unigrams:
    print(gram)
print("-" * 30)

# Bigrams (N=2)
bigrams = create_ngrams(text, 2)
print("Bigrams (N=2):")
for gram in bigrams:
    print(gram)
print("-" * 30)

# Trigrams (N=3)
trigrams = create_ngrams(text, 3)
print("Trigrams (N=3):")
for gram in trigrams:
    print(gram)
print("-" * 30)

# Example with a different N
four_grams = create_ngrams(text, 4)
print("4-grams (N=4):")
for gram in four_grams:
    print(gram)
print("-" * 30)
'''