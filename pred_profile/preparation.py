"""Préparation des variables, partagée par le notebook et le modèle enregistré."""
import numpy as np
import pandas as pd

QUANTI = ["effectif", "ca_total_FL", "ca_export_FK", "endettement",
          "evo_benefice", "ratio_benef", "evo_effectif", "evo_risque", "age"]
QUALI = ["type_com", "activite", "actionnaire", "forme_jur_simpl", "chgt_dir"]
# chaque tranche de risque est remplacée par un nombre
RISQUE = {"7": 7, "8-10": 9, "11-13": 12, "14": 14}
NUMERIQUES = QUANTI + ["risque"]


def variables(df):
    """Colonnes utiles à la prédiction (ni code_cr, ni dept, ni rdv)."""
    X = df[QUANTI].copy()
    X["risque"] = df["risque"].astype(str).map(RISQUE).astype(float)
    for c in QUALI:
        X[c] = df[c].astype(str)
    return X


def log_signe(x):
    """sign(x) * log(1 + |x|) : réduit le poids des très grandes valeurs."""
    return np.sign(x) * np.log1p(np.abs(x))
