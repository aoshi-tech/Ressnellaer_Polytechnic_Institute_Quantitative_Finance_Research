from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt
import PyPDF2

foodRetailDocuments = ['FoodRetail2012.pdf', 'FoodRetail2013.pdf', 'FoodRetailFeb2014.pdf',
                       'FoodRetail2015.pdf', 'FoodRetail2018.pdf', 'FoodRetail2020.pdf',
                       'FoodRetail2021.pdf', 'FoodRetailFeb2021.pdf', 'FoodRetail2023.pdf']
total_text = ''
for document in foodRetailDocuments:
    pdf_file = open(document, 'rb')
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    num_pages = len(pdf_reader.pages)
    print(f"Number of pages: {num_pages}")

    for page_num in range(num_pages):
        page = pdf_reader.pages[page_num]
        page_text = page.extract_text()
        total_text += page_text

stopwords = set(STOPWORDS)
new_words = {'food', 'food retail', 'PHO TOCOPIED', "N E", "E T", "E", "T L", "T  L",
             "LICENSE D", "TOCOPIED Page", "N", "D PRODUC", "PHO  TOCOPIED",
             "D PRODUC", "LICENSE D", "TOCOPIED Page", "PROFIL", "T  L", "PRODUC T",
             "Retail MARKETLIN", "TOCOPIED  Page", "Profiles MARKETLIN", "TL", "Vice President",
             "Senior Vice", "Senior Management", "LICENSE D  PRODUC T", "Senior Management",
             "T   L", "D PRODUCE", "Retail MARKETLIN", "SOURCE MARKE","United  State",
             "Senior  Management", "United", "State", "Senior", "Management", "T", "D"
             "PHO", "States", "Vice", "key", "President", "SOURCE", "PRODUC", "LICENSE", "U",
             "L", "D", "S", "M", "Figure", "Executive", "Page", "Officer Chief", "Profile",
            "cost Non"}
new_stopwords = stopwords.union(new_words)
plt.rcParams['figure.figsize'] = (10,10)

a = WordCloud(max_font_size=50, max_words = 50, background_color= "white",
                      stopwords=new_stopwords, colormap = 'flag', collocations= False).generate(total_text)

plt.plot()
plt.imshow(a, interpolation='bilinear')
plt.axis("off")
plt.show()
