import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data_indicateurs"
OUT_DIR = BASE_DIR / "processed"

OUT_DIR.mkdir(exist_ok=True)

sources = {
    "social_raw.csv": DATA_DIR / "comm-idf-dataiss.csv",
    "population_raw.csv": DATA_DIR / "données-communale-sur-lapop-IDF.json",
    "demographie_raw.csv": DATA_DIR / "indicateur-démographique.json",
    "chomage_raw.csv": DATA_DIR / "taux-de-chomage-IDF.json",
}

for output_file, source_file in sources.items():

    if not source_file.exists():
        print(f"⚠️ fichier introuvable : {source_file.name}")
        continue

    if source_file.suffix == ".csv":
        df = pd.read_csv(source_file)
    else:
        df = pd.read_json(source_file)

    output_path = OUT_DIR / output_file

    df.to_csv(output_path, index=False)

    print(f"✅ créé : {output_file} | shape={df.shape}")

print("✅ Extraction indicateurs terminée")