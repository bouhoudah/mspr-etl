import json
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "Data"
OUT_DIR = BASE_DIR / "processed"
OUT_DIR.mkdir(exist_ok=True)

F_T1 = DATA_DIR / "élections-1er-tour-IDF.json"
F_T2 = DATA_DIR / "élections-2e-tour-IDF.json"

def load_json(path: Path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def to_records(obj):
    """
    Retourne une liste de dicts exploitable par pandas.
    Gère les JSON:
    - liste de dicts
    - dict contenant une clé "data"/"records"/etc.
    """
    if isinstance(obj, list):
        return obj
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, list) and len(v) > 0 and isinstance(v[0], dict):
                return v
        return [obj]
    raise TypeError(f"Format JSON non supporté: {type(obj)}")

raw1 = load_json(F_T1)
raw2 = load_json(F_T2)

df1 = pd.json_normalize(to_records(raw1))
df2 = pd.json_normalize(to_records(raw2))

print("Tour 1 shape:", df1.shape)
print("Tour 2 shape:", df2.shape)

print("\n--- Colonnes Tour 1 (30 premières) ---")
print(df1.columns.tolist()[:30])

print("\n--- Colonnes Tour 2 (30 premières) ---")
print(df2.columns.tolist()[:30])

print("\n--- Head Tour 1 ---")
print(df1.head(3).to_string(index=False))

print("\n--- Head Tour 2 ---")
print(df2.head(3).to_string(index=False))

df1.to_csv(OUT_DIR / "elections_t1_raw.csv", index=False)
df2.to_csv(OUT_DIR / "elections_t2_raw.csv", index=False)
print("\n✅ Exports:", OUT_DIR / "elections_t1_raw.csv", "et", OUT_DIR / "elections_t2_raw.csv")