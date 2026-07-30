import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("../Datasets/dataset.csv")

class_counts = df["Label"].value_counts()

print(class_counts)

plt.figure(figsize=(8,5))
class_counts.plot(kind="bar")

plt.title("Class Distribution")
plt.xlabel("Motion Class")
plt.ylabel("Number of samples")

plt.grid(axis="y")
plt.show()
