from nltk.tokenize import word_tokenize  # Tokenizes text into words
from nltk.util import ngrams
import PyPDF2
from nltk.corpus import stopwords
from nltk.stem.wordnet import WordNetLemmatizer
from nltk import pos_tag


def is_number_like(s):
    # Important: Ensure you handle potential leading/trailing spaces if your tokens might have them
    s_temp = s.strip().replace(' ', '')
    s_cleaned = s_temp.strip().replace(',', '')
    try:
        float(s_cleaned)
        return True
    except ValueError:
        return False

test = "FoodAndSupportServicesInternationalMember"
print(word_tokenize(test))

def clean_text(text_string):
    # Step 1: Tokenize the string into words
    words = word_tokenize(text_string.lower())  # Convert to lowercase for consistency
    lemmatized = [WordNetLemmatizer().lemmatize(w) for w in words]

    # Words less than 3 words
    temp = []
    for wor in lemmatized:
        if (len(wor) > 2):
            temp.append(wor)

    # Words are numeric values
    temp2 = []
    for wo in temp:
        if not is_number_like(wo):
            temp2.append(wo)

    # Punctuation
    temp3 = []
    for w in temp2:
        s = False
        for i in w:
            if i != '.':
                s = True
        if s:
            temp3.append(w)

    # Proper noun
    tagged_words = pos_tag(temp3)
    temp4 = []
    for s in tagged_words:
        if s[1] == 'NNP' or s[1] == 'NNPS':
            z = 1
        else:
            temp4.append(s[0])

    temp5 = ''
    for s in temp4:
        temp5 += s + " "
    temp6 = temp5.lower()
    lemmatized = word_tokenize(temp6)

    english_stopwords = set(stopwords.words('english'))
    my_stopwords = {'inc.', 'produc', 'vice', 'photocopied', 'marketline', 'marketlin', 'board',
                    'www', 'million', 'billion', 'licensed', 'tocopied', 'president', 'pho',
                    'officer', 'management', 'senior', 'chief', 'executive', 'copyright',
                    'however', 'cagr', 'profil', 'director'}

    fullStopwords = my_stopwords.union(english_stopwords)
    cleaned_text = [t for t in lemmatized if t not in fullStopwords]
    return cleaned_text


def create_ngrams(text_string, n):
    # Step 2: Generate N-grams from the word tokens
    n_grams = list(ngrams(text_string, n))

    return n_grams


def rowOfFrequencies(text):
   cleaned_text = clean_text(text)
   print(cleaned_text)
   cutAttributes = ["food","construct","market","material","municipal","assessment","bio","product",
                    "sector","oriented","software","test","engineering","industry","delivery","service",
                    "project","stakeholders","evaluation","building","consulting","opportunities",
                    "maintenance","waste","human","process","field","operation","design","commission",
                    "manage","risk","solution","volume","comprehensive","action","structure","develop",
                    "provide","logistics","climate","science","support","eco","recycled","capture",
                    "renewable","carbon"]
   word_clusters = [
       ["food"],
       ["construct"],
       ["market"],
       ["material", "raw"],
       ["municipal", "action", "assessment", "bio", "bus", "capabilities", "capture", "chemical", "commission",
        "composite", "comprehensive", "consulting", "design", "elements", "employed", "evaluation", "finance",
        "generation", "maintenance", "obtained", "oriented", "recycled", "regard", "renewable", "science", "section",
        "semi", "software", "solution", "stakeholders", "studies", "technical", "test", "tool", "waste", "wood"],
       ["assessment", "bio", "comprehensive", "consulting", "evaluation", "finance", "maintenance", "municipal",
        "project", "software", "solution", "stakeholders", "studies", "technical", "test"],
       ["bio", "action", "assessment", "capabilities", "capture", "carbon", "commission", "comprehensive", "consulting",
        "design", "employed", "evaluation", "finance", "logistics", "maintenance", "municipal", "software", "solution",
        "stakeholders", "studies", "support", "technical", "test", "tool", "waste", "wood"],
       ["product"],
       ["sector"],
       ["oriented", "bus", "comprehensive", "machine", "municipal", "offer", "section", "service", "solution", "test"],
       ["software", "assessment", "bio", "commission", "comprehensive", "consulting", "design", "evaluation", "field",
        "logistics", "maintenance", "municipal", "solution", "stakeholders", "studies", "technical", "test", "tool",
        "wood"],
       ["test", "action", "assessment", "bio", "capabilities", "commission", "comprehensive", "cycle", "design",
        "elements", "employed", "evaluation", "logistics", "municipal", "oriented", "regard", "section", "software",
        "solution", "stakeholders", "studies", "support", "technical", "tool", "waste"],
       ["engineering"],
       ["industry"],
       ["delivery", "service"],
       ["service", "delivery", "oriented"],
       ["project", "assessment"],
       ["stakeholders", "assessment", "bio", "capabilities", "capture", "commission", "consulting", "employed",
        "evaluation", "generation", "municipal", "process", "regard", "software", "solution", "studies", "test",
        "waste"],
       ["evaluation", "action", "assessment", "bio", "capabilities", "capture", "consulting", "design", "employed",
        "foundation", "municipal", "semi", "software", "solution", "stakeholders", "studies", "technical", "test",
        "tool", "waste"],
       ["building"],
       ["consulting", "assessment", "bio", "design", "evaluation", "finance", "municipal", "planning", "software",
        "solution", "stakeholders", "studies"],
       ["opportunities", "develop", "needed", "structure"],
       ["maintenance", "assessment", "bio", "comprehensive", "field", "municipal", "operation", "software"],
       ["waste", "bio", "capture", "carbon", "chemical", "commission", "emissions", "employed", "evaluation",
        "municipal", "renewable", "stakeholders", "test"],
       ["human", "asset", "corporate", "internal", "manage"],
       ["process", "stakeholders"],
       ["field", "maintenance", "operation", "software"],
       ["operation", "field", "maintenance"],
       ["design", "bio", "consulting", "evaluation", "municipal", "software", "test"],
       ["commission", "action", "bio", "capture", "carbon", "composite", "emissions", "municipal", "obtained",
        "recycled", "regard", "software", "solution", "stakeholders", "test", "waste"],
       ["manage", "human", "risk"],
       ["risk", "manage"],
       ["solution", "assessment", "bio", "capabilities", "commission", "consulting", "cycle", "employed", "evaluation",
        "municipal", "oriented", "software", "stakeholders", "technical", "test", "tool"],
       ["volume"],
       ["comprehensive", "achieved", "assessment", "bio", "finance", "maintenance", "municipal", "oriented", "software",
        "studies", "test"],
       ["action", "availability", "bio", "capture", "carbon", "climate", "commission", "decision", "effect",
        "emissions", "evaluation", "municipal", "obtained", "perceived", "positive", "reduce", "regard", "regulatory",
        "relationship", "review", "shows", "sustainable", "test", "theoretical", "theory"],
       ["structure", "climate", "existing", "needed", "opportunities", "positive"],
       ["develop", "opportunities"],
       ["provide", "foundation"],
       ["logistics", "bio", "software", "support", "test"],
       ["climate", "action", "behavior", "economic", "economy", "external", "perceived", "structure"],
       ["science", "bus", "clean", "health", "municipal"],
       ["support", "bio", "logistics", "test"],
       ["eco"],
       ["recycled", "chemical", "clean", "commission", "composite", "municipal", "obtained", "regard", "repair", "semi",
        "technical"],
       ["capture", "action", "bio", "carbon", "commission", "emissions", "evaluation", "municipal", "shows",
        "stakeholders", "waste"],
       ["renewable", "chemical", "municipal", "waste"],
       ["carbon", "action", "bio", "capture", "commission", "emissions", "repair", "waste"]
   ]
   words = []
   print(len(cutAttributes))
   for i in range(len(cutAttributes)):
       tempCount = 0
       for word in word_clusters[i]:
           tempCount += cleaned_text.count(word)
       words.append(tempCount)
   return words



def getFrequency(word, text):
    count = 0
    processed_word = word.lower().split(" ")
    intermediate_text = word_tokenize(text.lower())
    processed_text = create_ngrams(intermediate_text, len(processed_word))
    for i in processed_text:
        l = False
        for s in range(len(processed_word)):
            if processed_word[s] in i[s]:
                l = True
            else:
                l = False
                break
        if l:
            count += 1
    return count
               #word to check, output, year
def checkDupes(word, text, year, index):
    if index < len(text[year]) and word in text[year][index]:
        return text[f'{year} frequency'][index] + checkDupes(word, text, year, index + 1)
    else:
        return 0

def readDoc(document):
    allTheText = ""
    pdf_file = open(document, 'rb')
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    num_pages = len(pdf_reader.pages)
    # print(f"Number of pages: {num_pages}")

    for page_num in range(num_pages):
        page = pdf_reader.pages[page_num]
        page_text = page.extract_text()
        allTheText += page_text

    return allTheText.lower()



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

sample_text = "The circular economy model emphasizes reuse, recycling, and resource efficiency in production systems. In a circular economy, materials are reused, repurposed, and kept in use for as long as possible, minimizing waste and maximizing value."

allTheText = ""
#for Subsector in allFoodSubsectors:
"""
for document in NonResidentialConstruction:
    pdf_file = open(document, 'rb')
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    num_pages = len(pdf_reader.pages)
    # print(f"Number of pages: {num_pages}")

    for page_num in range(num_pages):
        page = pdf_reader.pages[page_num]
        page_text = page.extract_text()
        allTheText += page_text

#bigrams = create_ngrams(clean_text(sample_text), 2)
#print(bigrams)
"""
