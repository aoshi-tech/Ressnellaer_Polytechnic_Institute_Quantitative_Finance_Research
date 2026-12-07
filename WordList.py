listA = {',', '.', ':', '%', '................................', '-', 'united', 'states',
                'food', '$', '(', ')', 'e', 'n', 'r', 'l', 'k', 'foods', '|', 'produc', 'marketlin',
                'profil', '©', 'pho', 'tocopied', 'page', 'license', 'marketline', '&', 's', '2011',
                '0072', '2013', 'us', '2012', 'years', 'total', 'inc.', 'senior', 'management', 'year',
                'also', 'new', '2014', 'president', '2009', 'billion', '1', '2', 'vice', '2010',
                'million', "'s", 'non', ';', '2008', '2017', '2015', 'net', 'organic', "’", "canned",
                "baby", "deli", 'frozen', 'may', '10', 'however', 'markets', '11', '2018', 'per', '12',
                'u', 'key', }

listB = {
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


for word in listA:
    if word not in listB and len(word) > 2:
        listB.add(word)
print(listB)
