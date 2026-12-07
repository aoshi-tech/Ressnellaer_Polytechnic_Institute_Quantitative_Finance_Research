import os
import re
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import nltk
from collections import Counter
from wordcloud import WordCloud
from nltk import bigrams
import matplotlib.pyplot as plt
from collections import defaultdict
import PyPDF2

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk_stopwords = set(stopwords.words('english'))

custom_stopwords = {
    'table', 'figure', 'page', 'data', 'year', 'report', 'industry', 'marketline',
    'profile', 'section', 'source', 'value', 'product', 'products', 'food',
    'analysis', 'number', 'appendix', 'www', 'com', 'copyright', 'licensed',
    'photocopied', 'united', 'state', 'market', 'organic', 'also',
    'company', 'senior', 'retail', 'key', 'store', 'growth', 'million', 'revenue',
    'executive', 'grocery', 'president', 'vice', 'frozen', 'retailer', 'walmart',
    'business', 'power', 'total', 'player', 'asset', 'billion', 'brand', 'offer',
    'share', 'financial', 'new', 'buyer', 'baby', 'canned', 'board', 'including',
    'chilled', 'net', 'costco', 'deli', 'employee', 'management', 'chief', 'kroger',
    'sale', 'liability', 'rivalry', 'income', 'fact', 'cost', 'officer', 'ha',
    'rate', 'corporation', 'entrant', 'may', 'fiscal', 'target', 'annual',
    'increase', 'however', 'director', 'non', 'nestle', 'profit', 'large', 'wa',
    'wholesale', 'america', 'per', 'include', 'canada', 'size', 'one', 'includes',
    'head', 'club', 'driver', 'profitability', 'customer', 'name', 'sell',
    'financials', 'cagr', 'strong', 'three', 'across', 'membership', 'mexico',
    'end', 'manufacturer', 'china', 'india', 'states', 'usa', 'russia', 'germany', 'france',
    'japan', 'brazil', 'italy', 'canada', 'australia', 'south', 'korea',
    'indonesia', 'saudi', 'arabia', 'turkey', 'kingdom', 'spain',
    'netherlands', 'switzerland', 'sweden', 'argentina', 'poland', 'belgium',
    'norway', 'austria', 'iran', 'south', 'africa', 'nigeria', 'pakistan',
    'bangladesh', 'egypt', 'thailand', 'philippines', 'vietnam', 'colombia',
    'chile', 'malaysia', 'romania', 'ukraine', 'czech', 'denmark', 'greece',
    'singapore', 'israel'
}

ConstructionMaterials = ['ConstructionAndEngineering2012.pdf', 'ConstructionAndEngineering2013.pdf', 'ConstructionAndEngineeringSept2012.pdf',
                        'ConstructionMaterials2013,pdf', 'ConstructionMaterials2014.pdf', 'ConstructionMaterials2015.pdf',
                         'ConstructionMaterials2016.pdf', 'ConstructionMaterials2017.pdf', 'ConstructionMaterials2022.pdf']
NonResidentialConstruction = ['NonResidentialConstruction2018.pdf', 'NonResidentialConstruction2019.pdf', ]
ResidentialConstruction = ['ResidentialConstruction2016.pdf', 'ResidentialConstruction2017.pdf', 'ResidentialConstruction2018.pdf',
                           'ResidentialConstruction2019.pdf', 'ResidentialConstruction2021.pdf', 'ResidentialConstruction2022.pdf',
                           'ResidentialConstruction2023.pdf']

ResidentialSubsectors = [ConstructionMaterials, NonResidentialConstruction, ResidentialConstruction]

# combining stopword sets
stop_words = nltk_stopwords.union(custom_stopwords)
lemmatizer = WordNetLemmatizer()

# Directory with all PDF reports
folder_path = "data/"
all_lemmas = []
report_stats = []

### Looping through all PDFs in folder
for Subsector in ResidentialSectors:
    word_count = 0
    lemmad_count = 0
    for document in Subsector:
        full_text = ''

        pdf_file = open(document, 'rb')
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        num_pages = len(pdf_reader.pages)
        # print(f"Number of pages: {num_pages}")

        for page_num in range(num_pages):
            page = pdf_reader.pages[page_num]
            page_text = page.extract_text()
            full_text += page_text

        #tokenize and clean
        tokens = word_tokenize(full_text)
        tokens = [w.lower() for w in tokens if w.isalpha() and len(w) > 2]
        lemmatized = [lemmatizer.lemmatize(w) for w in tokens]
        filtered = [w for w in lemmatized if w not in stop_words]
        lemmas = filtered
        word_count += len(tokens)
        lemmad_count += len(filtered)
        # collect stats
        report_stats.append({
            "filename": document,
            "original_word_count": len(tokens),
            "lemma_word_count": len(lemmas)
        })

        all_lemmas.extend(lemmas)

    print(word_count)
    print(lemmad_count)

###WORD COUNT BY FILE PRINTED LIST
# Output Report Stats for Slide
print("\n=== Report Summary (Alphabetical Order) ===")
for stat in sorted(report_stats, key=lambda x: x['filename'].lower()):
    print(f"{stat['filename']}:")
    print(f" - Total Word Count: {stat['original_word_count']}")
    print(f" - Word Count after Lemmatization: {stat['lemma_word_count']}")
    print("")