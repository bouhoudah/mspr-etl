import pandas as pd

df = pd.read_csv("processed/indicateurs_clean.csv")

cols_keep = [
    "insee",
    "pop",
    "rdisp_med",
    "tx_chom",
    "tx_bac",
    "c20_fammono",
    "qlfmono",
    "apl"
]

df_ml = df[cols_keep]

print("Shape indicateurs ML :", df_ml.shape)

df_ml.to_csv("processed/indicateurs_ml.csv", index=False)

print("✅ indicateurs_ml.csv créé")