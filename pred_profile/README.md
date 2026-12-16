# Prédiction du profil d'une entreprise

## Objectif

Prédire le profil (1 à 4) d'une entreprise à partir de ses caractéristiques. Les profils viennent du k-means à 4 groupes (`../out_typologie/resultat_k4.csv`, colonne `profil_kmeans`).

## Contenu

| Fichier | Rôle |
|---|---|
| `prediction_profil.ipynb` | Comparaison des modèles, évaluation, arbre lisible, enregistrement |
| `preparation.py` | Préparation des variables, nécessaire aussi pour recharger le modèle |
| `modele_profil.joblib` | Modèle retenu (régression logistique) |
| `comparaison_modeles.csv` | Résultats de la validation croisée |
| `matrice_confusion.png` | Erreurs du modèle retenu sur le jeu de test |
| `arbre_profils.png`, `importance_variables.png` | Arbre de profondeur 4 |

## Données

- 106 086 entreprises : 84 868 pour l'entraînement, 21 218 pour le test (découpage stratifié).
- Variables : `effectif`, `ca_total_FL`, `ca_export_FK`, `endettement`, `evo_benefice`, `ratio_benef`, `evo_effectif`, `evo_risque`, `age`, `risque`, `type_com`, `activite`, `actionnaire`, `forme_jur_simpl`, `chgt_dir`.
- `code_cr`, `dept` et `rdv` ne sont pas utilisées, comme pour le clustering.

## Méthode

1. `risque` est remplacé par un nombre (7, 9, 12, 14) et les variables qualitatives sont codées en 0/1.
2. Pour la régression logistique, les variables numériques sont transformées en `sign(x) * log(1 + |x|)` puis standardisées, comme pour le clustering.
3. Les modèles sont comparés par validation croisée à 5 plis sur le jeu d'entraînement. La préparation est recalculée dans chaque pli.
4. Le modèle ayant la meilleure précision de validation est évalué sur le jeu de test.

## Résultats (validation croisée)

| Modèle | Précision | Précision équilibrée | Précision à l'entraînement |
|---|---|---|---|
| Arbre, profondeur 4 | 75,8 % | 72,2 % | 75,9 % |
| Arbre, profondeur 8 | 85,6 % | 84,3 % | 86,9 % |
| Arbre illimité | 91,7 % | 91,3 % | 100 % |
| Forêt aléatoire (200 arbres) | 95,8 % | 95,5 % | 100 % |
| Gradient boosting | 97,5 % | 97,4 % | 99,6 % |
| **Régression logistique** | **99,4 %** | **99,4 %** | 99,5 % |

Sur le jeu de test, la régression logistique obtient **99,44 %** de précision (99,45 % en précision équilibrée), avec un rappel d'au moins 99,3 % pour chacun des 4 profils.

## Pourquoi la régression logistique est la meilleure

Le k-means sépare les groupes par des frontières droites dans l'espace des variables transformées. La régression logistique, avec la même transformation, apprend ce type de frontière. Les arbres découpent une variable à la fois et ont besoin de beaucoup de règles pour approcher ces frontières.

## Arbre de décision : pour expliquer

L'arbre de profondeur 4 est nettement moins précis (76,0 % sur le test), mais il donne des règles lisibles. Il utilise surtout `risque`, puis le chiffre d'affaires et d'autres variables comme l'âge, l'effectif ou le chiffre d'affaires à l'export.

## Utilisation

Depuis ce dossier :

```python
import joblib
import pandas as pd
from preparation import variables

modele = joblib.load("modele_profil.joblib")
entreprises = pd.read_csv("../out_typologie/resultat_k4.csv", encoding="latin-1").head()
print(modele.predict(variables(entreprises)))
```

Une nouvelle base doit contenir les mêmes colonnes, avec les mêmes unités et les mêmes libellés. Une modalité inconnue est ignorée. Ne charger que des fichiers `.joblib` de confiance. Testé avec scikit-learn 1.9.1.

## Limites

- Le profil n'est pas une information observée : il a été calculé par k-means à partir de ces mêmes variables. La précision de 99,4 % mesure la capacité à **reproduire le clustering**, pas à prédire un comportement de l'entreprise.
- Les groupes eux-mêmes sont peu séparés (silhouette faible) : une bonne précision ne prouve pas que les profils sont pertinents.
- Le k-means a été appris sur toute la base, jeu de test compris.
- Si le clustering est refait, le modèle doit être réentraîné, car la numérotation des profils peut changer.
