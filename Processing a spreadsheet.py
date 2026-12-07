import pandas

df = pandas.read_csv('../Learning Python/Refined_Dict.csv')

final_dict = {
    'index': [],
    'word': []
}
s = 0
for i in range(len(df)):
    try:
        a = df.iloc[i][1]
        if(len(a) > 0):
            if(a != 'BOCKEN' and a != 'WORD/ PHRASE'):
                s = s + 1
                final_dict['word'].append(a)
                final_dict['index'].append(s)
                print(a)

    except Exception as e:
        print(f'Error: {e}')

print(final_dict)
df = pandas.DataFrame(final_dict)
df.to_csv('Final_Dict.csv', index=False)
