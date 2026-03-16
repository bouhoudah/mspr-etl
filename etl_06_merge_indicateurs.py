import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
IN_DIR = BASE_DIR / "processed"

social = pd.read_csv(IN_DIR / "social_clean.csv")
population = pd.read_csv(IN_DIR / "population_clean.csv")

# Harmoniser INSEE
for df in [social, population]:
    df["insee"] = pd.to_numeric(df["insee"], errors="coerce").astype("Int64").astype(str)

# Merge horizontal
indicateurs = social.merge(population, on="insee", how="left")

print("Shape social :", social.shape)
print("Shape population :", population.shape)
print("Shape indicateurs :", indicateurs.shape)

indicateurs.to_csv(IN_DIR / "indicateurs_clean.csv", index=False)

print("✅ indicateurs_clean.csv créé")
print(indicateurs.head())