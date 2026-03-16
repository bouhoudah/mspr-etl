from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
IN_DIR = BASE_DIR / "processed"
OUT_DIR = BASE_DIR / "processed"
OUT_DIR.mkdir(exist_ok=True)

t1 = pd.read_csv(IN_DIR / "elections_t1_raw.csv")
t2 = pd.read_csv(IN_DIR / "elections_t2_raw.csv")

def clean_cols(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
        .str.replace("-", "_", regex=False)
    )
    return df

t1 = clean_cols(t1)
t2 = clean_cols(t2)

# ✅ Harmoniser INSEE
# tour1: code_insee ; tour2: insee
if "code_insee" in t1.columns and "insee" not in t1.columns:
    t1 = t1.rename(columns={"code_insee": "insee"})
if "code_insee" in t2.columns and "insee" not in t2.columns:
    t2 = t2.rename(columns={"code_insee": "insee"})

# ✅ Ajouter la colonne tour
t1["tour"] = 1
t2["tour"] = 2

# ✅ Supprimer les gros champs géométriques si tu n’en as pas besoin
# (sinon les CSV deviennent énormes)
drop_big = [c for c in ["geo_shape.coordinates", "geo_shape.type"] if c in t1.columns]
t1 = t1.drop(columns=drop_big, errors="ignore")
t2 = t2.drop(columns=drop_big, errors="ignore")

# ✅ Harmoniser colonnes (union)
all_cols = sorted(set(t1.columns) | set(t2.columns))
t1 = t1.reindex(columns=all_cols)
t2 = t2.reindex(columns=all_cols)

df = pd.concat([t1, t2], ignore_index=True).drop_duplicates()

df.to_csv(OUT_DIR / "elections_t1_t2_clean.csv", index=False)
print("✅ Créé:", OUT_DIR / "elections_t1_t2_clean.csv", "shape:", df.shape)