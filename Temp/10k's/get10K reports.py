import os
import re
from sec_edgar_downloader import Downloader
import pandas as pd
import nltk
from nltk.stem import WordNetLemmatizer
from collections import Counter
from getWords import rowOfFrequencies

COMPANY_NAME = "Arin_Joshi_Researcher"
EMAIL_ADDRESS = "arin.joshi@gmail.com"
CUT_ATTRIBUTES = ["food", "construct", "market", "material", "municipal", "assessment", "bio", "product",
                  "sector", "oriented", "software", "test", "engineering", "industry", "delivery", "service",
                  "project", "stakeholders", "evaluation", "building", "consulting", "opportunities",
                  "maintenance", "waste", "human", "process", "field", "operation", "design", "commission",
                  "manage", "risk", "solution", "volume", "comprehensive", "action", "structure", "develop",
                  "provide", "logistics", "climate", "science", "support", "eco", "recycled", "capture",
                  "renewable", "carbon"]


def extract_sections_robust(raw_html):
    """
    Handles modern iXBRL and older HTML by cleaning tags first
    but preserving enough structure to find Item headers.
    """
    clean_html = re.sub(r'<(script|style).*?>.*?</\1>', '', raw_html, flags=re.DOTALL | re.IGNORECASE)

    text = re.sub(r'<[^>]+>', ' ', clean_html)
    text = re.sub(r'\s+', ' ', text)

    def find_last_index(pattern, text):
        matches = list(re.finditer(pattern, text, re.IGNORECASE))
        if not matches: return None
        for m in reversed(matches):
            if m.start() > len(text) * 0.05:
                return m.start()
        return matches[-1].start()

    patterns = {
        "Item 1": r"Item\s+1\b",
        "Item 1A": r"Item\s+1A\b",
        "Item 2": r"Item\s+2\b",
        "Item 7": r"Item\s+7\b",
        "Item 7A": r"Item\s+7A\b",
        "Item 8": r"Item\s+8\b"
    }

    idx = {k: find_last_index(v, text) for k, v in patterns.items()}

    content = ""
    # Extract 1 & 1A
    if idx["Item 1"] is not None:
        start = idx["Item 1"]
        end = next((x for x in [idx["Item 1A"], idx["Item 2"], len(text)] if x and x > start), len(text))
        content += text[start:end]

    if idx["Item 1A"] is not None:
        start = idx["Item 1A"]
        end = idx["Item 2"] or len(text)
        content += text[start:end]

    # Extract 7
    if idx["Item 7"] is not None:
        start = idx["Item 7"]
        end = idx["Item 7A"] or idx["Item 8"] or len(text)
        content += text[start:end]

    return content


def get_ticker_matrix(ticker, sic):
    dl = Downloader(COMPANY_NAME, EMAIL_ADDRESS)
    try:
        print(f"Requesting 10-Ks for: {ticker}...")
        dl.get("10-K", ticker, limit=10)
    except Exception as e:
        print(f"  [ERROR] Skipping {ticker}: {e}")
        return 'continue'

    base_dir = os.path.join("sec-edgar-filings", ticker, "10-K")
    matrix = []

    for root, dirs, files in os.walk(base_dir):
        for file in files:
            if file.endswith((".txt", ".htm", ".html")):
                path = os.path.join(root, file)

                if os.path.getsize(path) < 5000: continue

                with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                    raw = f.read()

                date_match = re.search(r"FILED AS OF DATE:\s+(\d{8})", raw)
                if date_match:
                    date = date_match.group(1)
                else:
                    date = f"Unknown_Date_{os.path.basename(os.path.dirname(path))}"
                body = extract_sections_robust(raw)

                if len(body) > 1000:
                    freqs = rowOfFrequencies(body)
                    matrix.append([ticker, sic, date] + freqs)
                    print(f"Successfully processed {date}")
                else:
                    pass

    matrix.sort(key=lambda x: x[1], reverse=True)
    return matrix
our_companies = [('FLR', 1600), ('TPC', 1600), ('GVA', 1600), ('ROAD', 1600), ('NCRA', 1600), ('SLND', 1600),
                 ('SHIM', 1600), ('GLDD', 1600), ('ORN', 1600), ('AMRC', 1600), ('SENEA', 2033),
                 ('SJM', 2033), ('EAT', 5812), ('RAVE', 5812), ('BH', 5812), ('CBRL', 5812), ('WEN', 5812),
                 ('BDL', 5812), ('MCD', 5812), ('NROM', 5812), ('ARKR', 5812), ('JACK', 5812),
                 ('STKS', 5812), ('LOCO', 5812), ('SHAK', 5812), ('WING', 5812), ('SBUX', 5812),
                 ('FAT', 5812), ('VENU', 5812), ('VSTD', 5812), ('TWNP', 5812), ('BJRI', 5812),
                 ('RRGB', 5812), ('DPZ', 5812), ('CMG', 5812), ('NDLS', 5812), ('DENN', 5812), ('CNNE', 5812),
                 ('PZZA', 5812), ('DRI', 5812), ('KRUS', 5812), ('BTBD', 5812), ('BROS', 5812),
                 ('PTLO', 5812), ('REBN', 5812), ('CAVA', 5812), ('YUM', 5812), ('TXRH', 5812),
                 ('ARMK', 5812), ('RSTRF', 5812), ('GTIM', 5812), ('CAKE', 5812), ('YUMC', 5812),
                 ('FWRG', 5812), ('SG', 5812), ('QSR', 5812), ('BLMN', 5812), ('EME', 1731), ('IESC', 1731),
                 ('PWR', 1731), ('MTZ', 1623), ('DY', 1623), ('MTRX', 1623), ('CRKN', 1623), ('CTRI', 1623),
                 ('ESOA', 1623), ('PRIM', 1623), ('MYRG', 1623), ('GNLN', 5099), ('AENT', 5099), ('CAG', 2000),
                 ('GIS', 2040), ('FRPT', 2040), ('HAIN', 2000), ('BRBR', 2000), ('LSF', 2000), ('SFD', 2000),
                 ('INGR', 2040), ('BG', 2040), ('BGS', 2000), ('ARRT', 2000), ('SRXH', 2040)]

bigMatrix = []
for ticker, sic in our_companies:
    ticker_matrix = get_ticker_matrix(ticker, sic)
    if ticker_matrix == 'continue':
        continue
    for row in ticker_matrix:
        bigMatrix.append(row)

columns = ["Ticker", "SIC", "Date"] + CUT_ATTRIBUTES
pd.DataFrame(bigMatrix, columns=columns).to_csv(
    '../../../../../OneDrive/Documents/Arin/Circularity/companyAttributes.csv', header = True, index=False)