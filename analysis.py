import pandas as pd
df=pd.read_csv("cs_students.csv")



print(df)
print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())
print(df['GPA'])
print(df[['GPA','Name']])
print(df.loc[0])
print(df[df['GPA']>3.5])
print(df['Python'].unique())
print(df['Python'].nunique())
print(df.loc[0,'GPA'])
print(df['GPA'].mean())
print(df.sort_values('GPA'))
print(df[df['Python']=='Strong'])
print(df.isnull().sum())
clean=df[df['GPA']>3.5]
clean.to_csv('high_gpa_students.csv')