import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
df = pd.read_csv(BASE_DIR / "processed" / "dataset_model.csv")

print("Shape :", df.shape)
print("\nColonnes :")
print(df.columns.tolist())

print("\nValeurs manquantes (top 20) :")
print(df.isna().sum().sort_values(ascending=False).head(20))

print("\nTypes :")
print(df.dtypes)

print("\nAperçu colonnes utiles :")
cols = [c for c in ["insee", "libelle_de_la_commune", "tour", "participation_pct", "winner_part_exprimes", "pop", "rdisp_med", "tx_chom", "tx_bac"] if c in df.columns]
print(df[cols].head(10))