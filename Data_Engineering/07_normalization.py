import pandas as pd
from sklearn.preprocessing import MinMaxScaler

df = pd.read_csv("../Datasets/dataset.csv")


features = ["Ax","Ay","Az","Gx","Gy","Gz"]

scalar = MinMaxScaler()

df[features] = scalar.fit_transform(df[features])

print(df.head())
            
            