import pandas as pd

df = pd.read_csv("datasets/breast_cancer.csv")

df = df.drop(columns=["target"])

df.to_csv("datasets/breast_cancer_predict.csv", index=False)

print("Archivo creado")