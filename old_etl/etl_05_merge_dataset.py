import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Chargement des fichiers
elections = pd.read_csv(BASE_DIR / "processed" / "dataset_final_commune_tour.csv")
indic = pd.read_csv(BASE_DIR / "processed" / "indicateurs_clean.csv")

# Harmoniser la clé INSEE
elections["insee"] = (
    pd.to_numeric(elections["insee"], errors="coerce")
    .astype("Int64")
    .astype(str)
)

indic["insee"] = (
    pd.to_numeric(indic["insee"], errors="coerce")
    .astype("Int64")
    .astype(str)
)

print("Shape elections :", elections.shape)
print("Shape indicateurs :", indic.shape)

# Fusion
dataset = elections.merge(indic, on="insee", how="left")

print("Shape dataset fusionné :", dataset.shape)
print(dataset.head())

# Sauvegarde
dataset.to_csv(BASE_DIR / "processed" / "dataset_model.csv", index=False)

print("✅ dataset_model.csv créé")