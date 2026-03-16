import pandas as pd
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data_indicateurs"
OUT_DIR = BASE_DIR / "processed"

dfs = []

# ===== 1. Charger le CSV =====
csv_file = DATA_DIR / "comm-idf-dataiss.csv"
if csv_file.exists():
    df_csv = pd.read_csv(csv_file)
    df_csv.columns = (
        df_csv.columns.astype(str)
        .str.lower()
        .str.strip()
        .str.replace(" ", "_", regex=False)
    )
    dfs.append(df_csv)

# ===== 2. Charger les JSON =====
for json_file in DATA_DIR.glob("*.json"):
    df_json = pd.read_json(json_file)
    df_json.columns = (
        df_json.columns.astype(str)
        .str.lower()
        .str.strip()
        .str.replace(" ", "_", regex=False)
    )
    dfs.append(df_json)

# ===== 3. Concaténer =====
indicateurs = pd.concat(dfs, ignore_index=True)

# ===== 4. Harmoniser la clé INSEE =====
if "insee_com" in indicateurs.columns and "insee" not in indicateurs.columns:
    indicateurs = indicateurs.rename(columns={"insee_com": "insee"})
elif "insee_com" in indicateurs.columns and "insee" in indicateurs.columns:
    indicateurs["insee"] = indicateurs["insee"].fillna(indicateurs["insee_com"])
    indicateurs = indicateurs.drop(columns=["insee_com"])

# ===== 5. Supprimer colonnes dupliquées =====
indicateurs = indicateurs.loc[:, ~indicateurs.columns.duplicated()]

# ===== 6. Convertir colonnes dict/list en texte =====
for col in indicateurs.columns:
    indicateurs[col] = indicateurs[col].apply(
        lambda x: json.dumps(x, ensure_ascii=False) if isinstance(x, (dict, list)) else x
    )

# ===== 7. Nettoyer INSEE =====
if "insee" in indicateurs.columns:
    indicateurs["insee"] = (
        pd.to_numeric(indicateurs["insee"], errors="coerce")
        .astype("Int64")
        .astype(str)
    )

# ===== 8. Supprimer doublons seulement sur INSEE si possible =====
if "insee" in indicateurs.columns:
    indicateurs = indicateurs.drop_duplicates(subset=["insee"])
else:
    indicateurs = indicateurs.drop_duplicates()

print(indicateurs.head())
print(indicateurs.shape)
print(indicateurs.columns.tolist())

indicateurs.to_csv(OUT_DIR / "indicateurs_clean.csv", index=False)

print("✅ indicateurs_clean.csv créé")