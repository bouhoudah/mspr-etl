from pathlib import Path
import re
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
IN_FILE = BASE_DIR / "processed" / "elections_t1_t2_clean.csv"
OUT_DIR = BASE_DIR / "processed"
OUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(IN_FILE)

# Colonnes clés (présentes selon ta sortie)
keys = ["code_du_departement", "code_de_la_commune", "libelle_de_la_commune", "insee", "tour"]
for k in keys:
    if k not in df.columns:
        print("Colonnes disponibles:", df.columns.tolist())
        raise ValueError(f"Colonne manquante: {k}")

# Convertir les colonnes de base en numériques
base_num = [
    "inscrits", "abstentions", "votants", "blancs_et_nuls", "exprimes",
    "abs_ins", "vot_ins", "blnuls_ins", "blnuls_vot", "exp_ins", "exp_vot"
]
for c in base_num:
    if c in df.columns:
        df[c] = pd.to_numeric(df[c], errors="coerce")

# Features simples (ratios)
df["participation_pct"] = (df["votants"] / df["inscrits"]) * 100
df["abstention_pct"] = (df["abstentions"] / df["inscrits"]) * 100
df["blancs_nuls_pct"] = (df["blancs_et_nuls"] / df["votants"]) * 100

# Trouver toutes les colonnes voix_XX (voix_01, voix_02, ...)
voix_cols = [c for c in df.columns if re.fullmatch(r"voix_\d{2}", c)]
for c in voix_cols:
    df[c] = pd.to_numeric(df[c], errors="coerce")

# Calcul gagnant (max voix) + part des exprimés
df["winner_voix"] = df[voix_cols].max(axis=1) if voix_cols else pd.NA
df["winner_part_exprimes"] = (df["winner_voix"] / df["exprimes"]) * 100

# Dataset final léger
keep = [
    "code_du_departement", "libelle_du_departement",
    "code_de_la_commune", "libelle_de_la_commune", "insee",
    "tour",
    "inscrits", "abstentions", "votants", "blancs_et_nuls", "exprimes",
    "participation_pct", "abstention_pct", "blancs_nuls_pct",
    "winner_voix", "winner_part_exprimes"
]
keep = [c for c in keep if c in df.columns]
final = df[keep].copy()

final.to_csv(OUT_DIR / "dataset_final_commune_tour.csv", index=False)
print("✅ Dataset final créé:", OUT_DIR / "dataset_final_commune_tour.csv", "shape:", final.shape)
print("Colonnes:", final.columns.tolist())