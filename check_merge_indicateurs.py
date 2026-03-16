import pandas as pd

df = pd.read_csv("processed/indicateurs_clean.csv")

print("Shape :", df.shape)
print("Doublons INSEE :", df["insee"].duplicated().sum())
print("Colonnes :", df.columns.tolist())
print("Valeurs manquantes :")
print(df.isna().sum().sort_values(ascending=False).head(20))