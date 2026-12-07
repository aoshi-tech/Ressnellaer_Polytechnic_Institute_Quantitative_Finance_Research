from getWords import readDoc
import pandas as pd
'''
from getWords import getFrequency
from getWords import checkDupes


text = ('bro mAn brodie man bro bRo man man Brodie man bro')
find = ['bro', 'man', 'bROdie man', 'broDIe man bro']

output = {
    'words': [],
    'frequency': []
}



for i in range(len(find)):
    word = find[i]
    output['words'].append(word)

#output['frequency'] = ''
for word in find:
    output['frequency'].append(getFrequency(word, text))

#for key in output:
    #print(key)
    #print(output[key][1])

#print(output)

secondOutput = {
    '2011': ['talk', 'talk soon', 'talk soon bro', 'talk man'],
    '2011 frequency': [10,3,2,1]
}
count = 0

for key in secondOutput:
    if 'frequency' not in key:
        for word in secondOutput[key]:
            a = checkDupes(word, secondOutput, key, count)
            print(str(abs(int(secondOutput[f'{key} frequency'][count]) - (int(a) - int(secondOutput[f'{key} frequency'][count])))))
            count = count + 1


text = 'a man. man a lit. fit. bit rat rad cuh.'
split_text = text.split()
temp = ''
for word in split_text:
    temp = temp + ' ' + word
    if '.' in word:
        print(temp)
        temp = ''
        
'''

#print(readDoc('FoodRetail2021.pdf'))
df = pd.read_csv('MegaXL.csv')

sentence = '.  27 Figure 16: Vulcan Materials Company: assets & liabilities .'
split_sentence = sentence.split()
boo = False
for word in split_sentence:
    print(word)
    for i in range(len(df)):
        if df.iloc[i]['Words'] in word:
            boo = True
            print(df.iloc[i]['Words'])
    print(boo)
    boo = False
