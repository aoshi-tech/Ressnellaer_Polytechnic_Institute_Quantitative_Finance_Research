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
for Subsector in allResidentialSubsectors:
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
lemmatized = [WordNetLemmatizer().lemmatize(w) for w in text]
temp = []
for wor in lemmatized:
    if(len(wor) > 2):
        temp.append(wor)
lemmatized = temp

construction = [('construction', 2611), ('state', 1677), ('company', 1622), ('market', 1428), ('material', 1087), ('industry', 922), ('residential', 839), ('source', 697), ('license', 669), ('value', 667), ('page', 665), ('sector', 613), ('service', 609), ('key', 565), ('growth', 532), ('figure', 517), ('revenue', 464), ('building', 461), ('power', 461), ('engineering', 452), ('year', 447), ('segment', 445), ('new', 435), ('ratio', 422), ('profile', 414), ('project', 397), ('non', 381), ('home', 363), ('product', 359), ('buyer', 352), ('price', 350), ('cement', 343), ('business', 327), ('supplier', 319), ('financial', 318), ('asset', 311), ('player', 301), ('aggregate', 298), ('segmentation', 266), ('concrete', 263), ('net', 254), ('fact', 251), ('absolute', 249), ('forecast', 241), ('rivalry', 233), ('large', 231), ('total', 225), ('filing', 221), ('margin', 221), ('increase', 209), ('property', 205), ('country', 201), ('employee', 193), ('including', 191), ('data', 190), ('operation', 186), ('lennar', 183), ('group', 178), ('income', 178), ('corp', 178), ('geography', 177), ('information', 176), ('operating', 174), ('liability', 170), ('operates', 168), ('horton', 168), ('demand', 165), ('contractor', 163), ('2030', 162), ('offer', 159), ('compared', 156), ('-residential', 153), ('facility', 149), ('entrant', 147), ('exchange', 146), ('government', 146), ('substitute', 145), ('factor', 145), ('provides', 144), ('capital', 143), ('share', 141), ('annual', 141), ('fiscal', 140), ('website', 139), ('production', 139), ('number', 138), ('homebuilding', 136), ('infrastructure', 135), ('sale', 135), ('research', 133), ('inc', 131), ('leading', 130), ('development', 130), ('category', 128), ('per', 128), ('individual', 127), ('period', 125), ('one', 125), ('threat', 123), ('return', 123), ('2008', 121), ('plant', 121), ('related', 119), ('design', 119), ('activity', 119), ('december', 119), ('gas', 118), ('perini', 118), ('global', 116), ('north', 114), ('low', 114), ('europe', 113), ('vulcan', 112), ('sell', 112), ('major', 111), ('south', 108), ('include', 107), ('consumer', 106), ('strong', 106), ('high', 106), ('range', 106), ('turnover', 106), ('process', 104), ('client', 101), ('ready', 101), ('d.r', 101), ('mortgage', 101), ('2028', 100), ('tutor', 100), ('non-residential', 99), ('well', 99), ('head', 98), ('housing', 98), ('office', 97), ('analysis', 96), ('asia', 96), ('overall', 96), ('equity', 96), ('financials', 95), ('profitability', 95), ('five', 94), ('maintenance', 93), ('since', 91), ('build', 91), ('oil', 91), ('industrial', 90), ('supply', 90), ('definition', 88), ('degree', 88), ('fluor', 88), ('world', 88), ('heidelbergcement', 88), ('constant', 87), ('work', 87), ('asphalt', 87), ('equipment', 86), ('title', 86), ('current', 84), ('highly', 84), ('unit', 84), ('general', 84), ('macroeconomic', 84), ('bechtel', 83), ('site', 83), ('lafarge', 81), ('largest', 80), ('many', 80), ('east', 80), ('force', 79), ('stock', 79), ('contract', 78), ('pultegroup', 78), ('overview', 77), ('comprises', 77), ('association', 76), ('fax', 76), ('reported', 76), ('fy2020', 76), ('road', 75), ('international', 75), ('reach', 74), ('account', 74), ('gdp', 74), ('mark', 74), ('commercial', 74), ('moderate', 73), ('technology', 73), ('chemical', 73), ('population', 72), ('end', 72), ('support', 72), ('recorded', 72), ('developer', 72), ('telephone', 71), ('system', 71), ('produce', 71), ('manufacturer', 71), ('0794', 71), ('summary', 70), ('customer', 70), ('real', 70), ('influencing', 69), ('mean', 69), ('land', 69), ('estate', 69), ('index', 68), ('competition', 68), ('solution', 68), ('database', 68), ('builder', 68), ('brick', 68), ('house', 68), ('private', 67), ('scale', 67), ('manufacturing', 67), ('primarily', 67), ('sand', 67), ('trend', 67), ('economy', 66), ('inflation', 65), ('energy', 65), ('use', 65), ('debt', 65), ('civil', 64), ('increased', 64), ('quality', 64), ('0.8', 64), ('competitive', 64), ('-pacific', 63), ('2009', 63), ('loss', 63), ('secondary', 63), ('oldcastle', 63), ('-end', 62), ('compound', 61), ('raw', 61), ('example', 61), ('procurement', 60), ('fy2021', 60), ('regulation', 59), ('accurate', 59), ('job', 59), ('size', 58), ('ticker', 58), ('planning', 58), ('acquisition', 58), ('used', 57), ('existing', 57), ('york', 57), ('includes', 57), ('tool', 57), ('–15', 57), ('.....................', 56), ('fixed', 56), ('region', 56), ('extensive', 56), ('marketli', 56), ('2005', 56), ('......', 55), ('100', 55), ('level', 55), ('division', 55), ('continued', 55), ('local', 55), ('florida', 55), ('small', 54), ('likely', 54), ('recent', 54), ('line', 54), ('nuclear', 54), ('national', 54), ('single', 54), ('labor', 54), ('..............................', 53), ('expected', 53), ('usually', 53), ('mining', 53), ('subsidiary', 53), ('-house', 53), ('difficult', 53), ('–12', 52), ('–17', 52), ('..................', 52), ('asia-pacific', 52), ('less', 52), ('metric', 52), ('primary', 52), ('accounted', 52), ('using', 51), ('consists', 51), ('always', 51), ('important', 51), ('different', 51), ('within', 51), ('option', 51), ('nvr', 51), ('environmental', 50), ('metal', 50), ('washington', 50), ('usd', 50)]
food = [('market', 4085), ('state', 3141), ('company', 2389), ('product', 1984), ('retail', 1449), ('source', 1420), ('value', 1288), ('license', 1220), ('page', 1216), ('store', 1097), ('key', 1089), ('figure', 1075), ('growth', 991), ('industry', 974), ('revenue', 864), ('grocery', 864), ('price', 765), ('year', 737), ('ratio', 727), ('segment', 709), ('retailer', 685), ('consumer', 679), ('supplier', 639), ('business', 631), ('power', 613), ('profile', 612), ('total', 604), ('player', 581), ('asset', 561), ('brand', 558), ('offer', 545), ('share', 527), ('forecast', 516), ('segmentation', 497), ('financial', 494), ('new', 489), ('category', 483), ('buyer', 475), ('non', 473), ('distribution', 458), ('filing', 457), ('operates', 422), ('net', 422), ('including', 421), ('absolute', 397), ('2009', 385), ('employee', 385), ('international', 372), ('sale', 371), ('rivalry', 362), ('liability', 353), ('fact', 352), ('income', 349), ('country', 333), ('volume', 329), ('website', 324), ('supermarket', 321), ('general', 316), ('margin', 314), ('target', 302), ('entrant', 300), ('substitute', 300), ('merchandise', 298), ('large', 296), ('annual', 292), ('fiscal', 289), ('facility', 287), ('service', 285), ('geography', 284), ('2008', 284), ('threat', 283), ('increase', 281), ('warehouse', 279), ('operation', 267), ('exchange', 266), ('operating', 263), ('period', 262), ('per', 261), ('global', 256), ('stock', 255), ('compared', 255), ('data', 252), ('include', 249), ('information', 249), ('range', 248), ('size', 238), ('operated', 238), ('end', 237), ('meat', 232), ('one', 230), ('head', 226), ('produce', 225), ('club', 222), ('2007', 220), ('includes', 218), ('capital', 212), ('leading', 211), ('customer', 211), ('beverage', 211), ('research', 206), ('0853', 203), ('profitability', 200), ('fresh', 199), ('demand', 197), ('center', 197), ('membership', 197), ('sell', 195), ('return', 195), ('plant', 195), ('factor', 194), ('degree', 193), ('strong', 191), ('overall', 190), ('number', 189), ('high', 187), ('production', 187), ('financials', 186), ('private', 182), ('manufacturer', 180), ('item', 179), ('home', 176), ('2058', 175), ('europe', 173), ('vegetable', 171), ('reach', 169), ('sam', 169), ('account', 168), ('five', 168), ('fruit', 165), ('channel', 164), ('well', 164), ('wal', 162), ('two', 162), ('related', 161), ('current', 159), ('-mart', 159), ('office', 158), ('competition', 157), ('inc', 157), ('analysis', 156), ('quality', 156), ('division', 156), ('turnover', 156), ('health', 153), ('amazon', 153), ('processing', 152), ('s.a.', 149), ('definition', 149), ('2236', 149), ('world', 148), ('force', 147), ('north', 147), ('good', 147), ('limited', 144), ('whole', 143), ('100', 142), ('small', 140), ('low', 139), ('............................', 139), ('chain', 139), ('online', 139), ('comprises', 138), ('asia', 138), ('pharmacy', 138), ('switching', 138), ('supply', 134), ('grew', 132), ('since', 132), ('purchase', 132), ('loss', 131), ('–11', 130), ('average', 129), ('south', 129), ('many', 129), ('constant', 128), ('branded', 127), ('owned', 127), ('marketing', 127), ('macroeconomic', 126), ('gdp', 126), ('convenience', 126), ('various', 126), ('individual', 126), ('association', 125), ('foodservice', 125), ('cereal', 124), ('0.8', 123), ('summary', 121), ('although', 121), ('equity', 121), ('influencing', 120), ('-end', 120), ('database', 120), ('conagra', 120), ('meal', 119), ('recorded', 118), ('approximately', 118), ('overview', 117), ('moderate', 117), ('compound', 116), ('make', 116), ('ticker', 116), ('sold', 116), ('group', 115), ('process', 115), ('largest', 114), ('heinz', 114), ('format', 114), ('telephone', 113), ('label', 113), ('2216', 113), ('dairy', 112), ('–13', 112), ('continued', 112), ('–12', 111), ('hypermarket', 111), ('0928', 109), ('member', 109), ('population', 107), ('secondary', 107), ('co.', 107), ('2210', 107), ('jbs', 107), ('wide', 106), ('january', 106), ('1.6', 105), ('subsidiary', 105), ('need', 103), ('level', 103), ('unit', 103), ('.....................', 102), ('major', 102), ('extensive', 101), ('coffee', 100), ('region', 100), ('others', 100), ('larger', 100), ('kraft', 100), ('assessed', 99), ('............', 97), ('1.5', 97), ('long', 97), ('.............................', 96), ('snack', 96), ('drive', 96), ('due', 96), ('order', 96), ('drink', 96), ('index', 95), ('tool', 95), ('accounting', 94), ('-pacific', 94), ('often', 94), ('manufacturing', 94), ('metric', 94), ('...............................', 93), ('inflation', 93), ('consists', 93), ('nutrition', 93), ('case', 93), ('job', 93), ('expected', 92), ('available', 92), ('-house', 92), ('john', 92), ('scale', 91), ('apparel', 91), ('foot', 91), ('mean', 90), ('–17', 89), ('using', 89), ('accurate', 89), ('national', 89), ('–18', 89), ('increased', 88), ('significant', 88), ('offering', 88), ('leased', 88), ('ending', 88), ('pet', 88), ('activity', 88), ('pricing', 88), ('tyson', 88), ('puerto', 88), ('square', 88), ('independent', 87), ('among', 87), ('card', 87), ('.......................', 86), ('differentiation', 86), ('offered', 86), ('time', 86), ('fax', 86), ('several', 86), ('debt/asset', 85), ('rico', 85), ('ice', 84), ('alternative', 84), ('potential', 84), ('primary', 84)]

counter = 0
qq = []
for i in construction:
    for s in food:
        if i[0] == s[0]:
            counter += 1
            qq.append(i[0])

print(counter)
print(qq)

english_stopwords = set(stopwords.words('english'))
my_stopwords = {{'africa', 'ukraine', 'foods', 'cost', 'corporation', 'belgium', 'arabia',
                 'billion', 'spain', 'profit', 'saudi', 'may', 'brazil', 'pakistan',
                 'report', 'mexico', 'china', 'singapore', 'inc.', '0072', 'produc',
                 'vice', 'photocopied', 'marketline', 'russia', 'chile', 'name',
                 'malaysia', 'marketlin', 'japan', 'board',  'india', 'driver', 'across',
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
                 '2023', '2024', '2025'}}

fullStopwords = my_stopwords.union(english_stopwords)
cleaned_text = [t for t in lemmatized if t not in fullStopwords]

cnt = Counter(cleaned_text)
top_50 = heapq.nlargest(50, cnt.items(), key=lambda x: x[1])
top_100 = heapq.nlargest(100, cnt.items(), key=lambda x: x[1])
top_200 = heapq.nlargest(200, cnt.items(), key=lambda x: x[1])
top_300 = heapq.nlargest(300, cnt.items(), key=lambda x: x[1])


print(f"50 most frequent words:", top_50)
print(f"100 most frequent words:", top_100)
print(f"200 most frequent words:", top_200)
print(f"300 most frequent words:", top_300)

categories, values = zip(*top_50)

plt.bar(categories, values)
plt.xticks(fontsize=6)
plt.show()