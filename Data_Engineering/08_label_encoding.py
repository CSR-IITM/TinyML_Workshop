import pandas as pd
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv("../Datasets/dataset.csv")

encoder = LabelEncoder()

df["Label"] = encoder.fit_transform(df["Label"])

print(df.head())

print("\nLabel Mapping:")
for index, label in enumerate(encoder.classes_):
    print(f"{label}->{index}")