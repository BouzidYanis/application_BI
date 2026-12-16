"""base_prospect_cleaned_yanis.csv -> base_prospect_propre.csv

Étapes appliquées après nettoyage.py.
Usage : python nettoyage.py puis python finaliser.py
"""
from pathlib import Path

import pandas as pd

DOSSIER = Path(__file__).resolve().parent
ENTREE = DOSSIER / "base_prospect_cleaned_yanis.csv"
SORTIE = DOSSIER / "base_prospect_propre.csv"
ENCODAGE = "latin-1"


def finaliser(df):
    df = df.drop_duplicates().reset_index(drop=True)

    # ratio_benef sans objet quand le CA est nul -> médiane des autres entreprises
    ca_nul = df["ca_total_FL"] == 0
    df.loc[ca_nul, "ratio_benef"] = df.loc[~ca_nul, "ratio_benef"].median()

    # Valeurs manquantes
    df["chgt_dir"] = df["chgt_dir"].fillna(2).astype(int)          # 2 = inconnu
    df["evo_risque"] = df["evo_risque"].fillna(0)
    mode_dept = df.groupby("dept")["type_com"].transform(lambda s: s.mode().iloc[0])
    df["type_com"] = df["type_com"].fillna(mode_dept)

    # Formes juridiques : accents corrigés, modalités très rares regroupées
    df["forme_jur_simpl"] = df["forme_jur_simpl"].replace({
        "Societe anonyme": "Société anonyme",
        "Forme juridique agricole": "Autres",
        "Société civile": "Autres",
    })
    return df


def main():
    df = pd.read_csv(ENTREE, sep=",", encoding=ENCODAGE, dtype={"risque": str})
    resultat = finaliser(df)
    resultat.to_csv(SORTIE, index=False, encoding=ENCODAGE)
    print(f"{len(df)} -> {len(resultat)} lignes, "
          f"{resultat.isna().sum().sum()} valeurs manquantes -> {SORTIE.name}")


if __name__ == "__main__":
    main()
