import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
IN_DIR = BASE_DIR / "processed"
OUT_DIR = BASE_DIR / "processed"

def clean_cols(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = (
        df.columns.astype(str)
        .str.lower()
        .str.strip()
        .str.replace(" ", "_", regex=False)
        .str.replace("-", "_", regex=False)
    )
    return df

def normalize_insee(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    if "insee_com" in df.columns and "insee" not in df.columns:
        df = df.rename(columns={"insee_com": "insee"})
    elif "code_insee" in df.columns and "insee" not in df.columns:
        df = df.rename(columns={"code_insee": "insee"})
    elif "insee_com" in df.columns and "insee" in df.columns:
        df["insee"] = df["insee"].fillna(df["insee_com"])
        df = df.drop(columns=["insee_com"])

    if "insee" in df.columns:
        df["insee"] = pd.to_numeric(df["insee"], errors="coerce").astype("Int64").astype(str)

    return df

# ===== SOCIAL =====
social = pd.read_csv(IN_DIR / "social_raw.csv")
social = clean_cols(social)
social = normalize_insee(social)

cols_social = [
    "insee", "nom", "pop", "rdisp_med", "tx_bac", "tx_chom",
    "c20_fam", "c20_fammono", "ql3_20", "qlfmono", "apl", "fdep", "tx_o"
]
cols_social = [c for c in cols_social if c in social.columns]
social = social[cols_social].drop_duplicates(subset=["insee"])
social.to_csv(OUT_DIR / "social_clean.csv", index=False)

# ===== POPULATION =====
population = pd.read_csv(IN_DIR / "population_raw.csv")
population = clean_cols(population)
population = normalize_insee(population)

cols_population = [
    "insee", "nom", "popmun2012", "popmun2013", "popmun2014",
    "popmun2015", "popmun2016", "popmun2017", "tcam1217",
    "geo_shape", "geo_point_2d"
]
cols_population = [c for c in cols_population if c in population.columns]
population = population[cols_population].drop_duplicates(subset=["insee"])
population.to_csv(OUT_DIR / "population_clean.csv", index=False)

# ===== DEMOGRAPHIE =====
demographie = pd.read_csv(IN_DIR / "demographie_raw.csv")
demographie = clean_cols(demographie)
demographie = normalize_insee(demographie)

# On garde seulement les colonnes qui existent vraiment
candidate_demo_cols = [
    "insee", "nom", "population_3_20", "c20_fam", "c20_fammono",
    "ql3_20", "qlfmono", "rdisp_med", "tx_bac", "tx_o", "tx_chom", "apl", "fdep"
]
cols_demo = [c for c in candidate_demo_cols if c in demographie.columns]

# Si la table démographie n'apporte rien sauf INSEE/NOM, on la réduit proprement
if len(cols_demo) <= 2:
    cols_demo = [c for c in ["insee", "nom"] if c in demographie.columns]

demographie = demographie[cols_demo].drop_duplicates(subset=["insee"])
demographie.to_csv(OUT_DIR / "demographie_clean.csv", index=False)

# ===== CHOMAGE =====
chomage = pd.read_csv(IN_DIR / "chomage_raw.csv")
chomage = clean_cols(chomage)
chomage = normalize_insee(chomage)

# Dans ton fichier chômage, les taux semblent être par département/région, pas forcément par commune.
# On garde les colonnes réellement utiles si elles existent.
candidate_chomage_cols = [
    "insee", "nom", "annee", "numero_du_trimestre", "tx_chom",
    "paris", "seine_et_marne", "yvelines", "essonne",
    "hauts_de_seine", "seine_saint_denis", "val_de_marne",
    "val_d_oise", "ile_de_france", "france_metropolitaine"
]
cols_chomage = [c for c in candidate_chomage_cols if c in chomage.columns]

if "insee" in cols_chomage:
    chomage = chomage[cols_chomage].drop_duplicates(subset=["insee"])
else:
    chomage = chomage[cols_chomage].drop_duplicates()

chomage.to_csv(OUT_DIR / "chomage_clean.csv", index=False)

print("✅ social_clean.csv créé :", social.shape)
print("✅ population_clean.csv créé :", population.shape)
print("✅ demographie_clean.csv créé :", demographie.shape)
print("✅ chomage_clean.csv créé :", chomage.shape)
print("✅ Transformation indicateurs terminée")