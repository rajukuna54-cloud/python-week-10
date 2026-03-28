import pandas as pd
data = {
            'Name': ['Raju','Rahul','Ajay','Karthik','Satish'],
            'Marks': [8,9,7,8,5]
}
df = pd.DataFrame(data)
print('Original DataFrame:')
print(df)
df.loc[2, 'Marks'] = None
df['Marks'] = df['Marks'].fillna(df['Marks'].mean())
df['Name'] = df['Name'].str.upper()
df['Result'] = df['Marks'].apply(lambda x: 'Pass' if x >= 80 else 'Fail')
df = df.rename(columns={'Marks': 'Score'})
df['Bonus'] = df['Score'] + 5
print('\nModified & Cleaned DataFrame:')
print(df)
