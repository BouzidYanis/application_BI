"""Nettoyage de base_prospect.csv -> base_prospect_cleaned_yanis.csv

Mêmes étapes, dans le même ordre, que le notebook nettoyage.ipynb.
Usage : python nettoyage.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

DOSSIER = Path(__file__).resolve().parent
ENTREE = DOSSIER / "base_prospect.csv"
SORTIE = DOSSIER / "base_prospect_cleaned_yanis.csv"
ENCODAGE = "latin-1"      # encodage du fichier d'origine, conservé en sortie


def nettoyer_ca_total(df):
    """CA total négatif -> estimé par régression linéaire sur l'effectif."""
    erronees = df["ca_total_FL"] < 0
    fiables = df["ca_total_FL"] > 0
    pente, constante = np.polyfit(df.loc[fiables, "effectif"], df.loc[fiables, "ca_total_FL"], 1)
    estimation = pente * df.loc[erronees, "effectif"] + constante
    df.loc[erronees, "ca_total_FL"] = estimation.round().astype(int)
    print(f"ca_total_FL  : {erronees.sum()} valeurs négatives remplacées")
    return df


def nettoyer_ca_export(df):
    """CA export manquant ou erroné -> tirage parmi les entreprises comparables."""
    erronees = (df["ca_export_FK"] < 0) | (df["ca_export_FK"] > df["ca_total_FL"])
    df.loc[erronees, "ca_export_FK"] = np.nan
    a_remplacer = df["ca_export_FK"].isna()

    rng = np.random.default_rng(42)       # graine fixée -> résultats reproductibles

    def tirage(groupe):
        connus = groupe.dropna().values
        if len(connus) == 0:
            return groupe                 # rien à tirer : repli traité après
        manq = groupe.isna()
        groupe = groupe.copy()
        groupe[manq] = rng.choice(connus, size=manq.sum(), replace=True)
        return groupe

    # Tranches de chiffre d'affaires : déciles de ca_total_FL
    tr_ca = pd.qcut(df["ca_total_FL"], 10, labels=False, duplicates="drop").rename("tr_ca")
    df["ca_export_FK"] = df.groupby(["activite", tr_ca])["ca_export_FK"].transform(tirage)
    df["ca_export_FK"] = df.groupby("activite")["ca_export_FK"].transform(tirage)   # repli

    # L'export ne peut pas dépasser le CA total de l'entreprise
    plafond = df["ca_total_FL"].clip(lower=0)
    plafonnees = a_remplacer & (df["ca_export_FK"] > plafond)
    df.loc[plafonnees, "ca_export_FK"] = plafond[plafonnees]
    print(f"ca_export_FK : {a_remplacer.sum()} valeurs remplacées "
          f"(dont {plafonnees.sum()} plafonnées au CA total)")
    return df


def nettoyer_risque(df):
    """Supprime les risques 1-6, puis remplace les manquants par le mode du décile de ratio_benef."""
    nb_avant = len(df)
    df = df[df["risque"] != "1-6"].copy()
    print(f"risque       : {nb_avant - len(df)} lignes 1-6 supprimées")

    manquants = df["risque"].isna()
    decile = pd.qcut(df["ratio_benef"], 10, labels=range(1, 11))
    mode_decile = df.groupby(decile, observed=True)["risque"].agg(lambda s: s.mode().iloc[0])
    df.loc[manquants, "risque"] = decile[manquants].map(mode_decile).astype(str)
    print(f"risque       : {manquants.sum()} valeurs manquantes remplacées")
    return df


def nettoyer_endettement(df):
    """Endettement supérieur à 1 -> médiane du même risque et quintile de ratio_benef."""
    df.loc[df["endettement"] > 1, "endettement"] = np.nan
    manq = df["endettement"].isna()
    df["endet_impute"] = manq.astype(int)          # 1 = valeur imputée

    tr_rb = df.groupby("risque")["ratio_benef"].transform(
        lambda s: pd.qcut(s, 5, labels=False, duplicates="drop")).rename("tr_rb")
    med_fine = df.groupby(["risque", tr_rb])["endettement"].transform("median")
    med_risque = df.groupby("risque")["endettement"].transform("median")
    df["endettement"] = (df["endettement"].fillna(med_fine)
                                          .fillna(med_risque)
                                          .fillna(df["endettement"].median()))
    print(f"endettement  : {manq.sum()} valeurs imputées")
    return df


def main():
    df = pd.read_csv(ENTREE, sep=",", encoding=ENCODAGE)
    print(f"Lecture      : {len(df)} lignes, {df.shape[1]} colonnes")

    # L'ordre compte : ca_export_FK dépend de ca_total_FL, endettement dépend de risque
    for etape in (nettoyer_ca_total, nettoyer_ca_export, nettoyer_risque, nettoyer_endettement):
        df = etape(df)

    df.to_csv(SORTIE, index=False, encoding=ENCODAGE)
    print(f"Écriture     : {len(df)} lignes, {df.shape[1]} colonnes -> {SORTIE.name}")


if __name__ == "__main__":
    main()
