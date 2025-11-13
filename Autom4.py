import pandas as pd
import sys
import os

file1='E1KTNamen.xlsx'
file3='E3UsernameBezeichnung.xlsx'
key='kostenstelle'
#data1=pd.read_excel(file1) 
#data3=pd.read_excel(file3) 
df1=pd.read_excel(file1) 
df3=pd.read_excel(file3) 
if key not in df1.columns or key not in df3.columns : 
    raise KeyError(f"{key} not found in both files.")

#df3=pd.DataFrame(data3) 
#df=df1.join(df3, on=key_column)
merged_df=pd.merge(df1, df3, on= 'kostenstelle', how='inner')
merged_df.to_excel("DateiAndreas.xlsx", index= False)

# Menge= data.groupby('Bezeichnung').count()
# Betrag=df.groupby['Kostenstelle'].sum()
# total =Betrag*Menge