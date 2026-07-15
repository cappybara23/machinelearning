import pandas as pd

df = pd.read_excel("Lab Session Data.xlsx", sheet_name=1)

price = df.iloc[:, 3]

print(price)