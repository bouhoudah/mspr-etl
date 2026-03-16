import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
IN_DIR = BASE_DIR / "processed"

elections = pd.read_csv(IN_DIR / "dataset_final_commune_tour.csv")
indic = pd.read_csv(IN_DIR / "indicateurs_ml.csv")

# Harmoniser INSEE
for df in [elections, indic]:
    df["insee"] = pd.to_numeric(df["insee"], errors="coerce").astype("Int64").astype(str)

print("Shape elections :", elections.shape)
print("Shape indicateurs :", indic.shape)

# Merge final
dataset = elections.merge(indic, on="insee", how="left")

print("Shape dataset final :", dataset.shape)

dataset.to_csv(IN_DIR / "dataset_model.csv", index=False)

print("✅ dataset_model.csv créé")
print(dataset.head())