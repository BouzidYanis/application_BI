# Prédiction du profil d'une entreprise (arbre de décision)

## Objectif

Prédire le profil (1 à 4) d'une entreprise à partir de ses caractéristiques. Les profils viennent du k-means à 4 groupes (`../out_typologie/resultat_k4.csv`, colonne `profil_kmeans`).

## Choix du modèle

Un **arbre de décision de profondeur 6** est utilisé, parce qu'il est interprétable : chaque prédiction s'explique par au plus 6 conditions, dans les vraies unités.

## Contenu

| Fichier | Rôle |
|---|---|
| `prediction_profil.ipynb` | Choix de la profondeur, évaluation, règles, prédiction expliquée |
| `preparation.py` | Sélection des variables, nécessaire avant toute prédiction |
| `modele_profil.joblib` | Arbre retenu |
| `regles_arbre.txt` | Toutes les règles de l'arbre |
| `arbre_profils.png` | Dessin de l'arbre complet (aussi en `arbre_profils.svg`, à zoomer) |
| `importance_variables.png` | Variables les plus utilisées |
| `matrice_confusion.png` | Erreurs sur le jeu de test |
| `comparaison_profondeurs.csv` | Précision selon la profondeur |

## Données et méthode

- 106 086 entreprises : 84 868 pour l'entraînement, 21 218 pour le test (découpage stratifié).
- Variables : `effectif`, `ca_total_FL`, `ca_export_FK`, `endettement`, `evo_benefice`, `ratio_benef`, `evo_effectif`, `evo_risque`, `age`, `risque`, `type_com`, `activite`, `actionnaire`, `forme_jur_simpl`, `chgt_dir`.
- `code_cr`, `dept` et `rdv` ne sont pas utilisées, comme pour le clustering.
- `risque` est remplacé par un nombre (7, 9, 12, 14) et les variables qualitatives sont codées en 0/1. Aucune standardisation n'est nécessaire.
- La profondeur est comparée par validation croisée à 5 plis sur le jeu d'entraînement.

## Choix de la profondeur (validation croisée)

| Profondeur | Précision | Nombre de règles |
|---|---|---|
| 3 | 70,0 % | 8 |
| 4 | 75,8 % | 16 |
| 5 | 78,2 % | 32 |
| **6** | **81,3 %** | **64** |
| 7 | 83,8 % | 126 |
| 8 | 85,6 % | 239 |
| 10 | 88,8 % | 712 |

La profondeur 6 est un compromis choisi à la main : au-delà, la précision monte encore mais le nombre de règles devient difficile à lire. La valeur se change avec `PROF` dans le notebook.

## Résultats sur le jeu de test

Précision : **81,5 %** (précision équilibrée : 80,1 %).

| Profil | Précision | Rappel |
|---|---|---|
| 1 | 82,9 % | 87,5 % |
| 2 | 68,0 % | 75,2 % |
| 3 | 87,4 % | 74,2 % |
| 4 | 87,0 % | 83,4 % |

Le profil 2 est le plus difficile à prédire.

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

La fonction `expliquer` du notebook affiche les règles suivies pour une entreprise. Une nouvelle base doit contenir les mêmes colonnes, unités et libellés. Ne charger que des fichiers `.joblib` de confiance.

## Comparaison avec la régression logistique

La section 5 du notebook entraîne une régression logistique sur le même découpage (variables numériques transformées en `sign(x) * log(1 + |x|)` puis standardisées).

| Modèle | Précision validation | Précision test |
|---|---|---|
| Arbre de décision (profondeur 6) | 81,3 % | 81,5 % |
| Régression logistique | 99,4 % | 99,4 % |

Elle est plus précise car le k-means sépare les groupes par des frontières droites, qu'elle sait reproduire. Elle s'interprète par ses coefficients (`coefficients_logistique.csv`, `coefficients_logistique.png`, `matrice_confusion_logistique.png`), moins directement que les règles de l'arbre. Le modèle enregistré reste l'arbre.

## Limites

- Environ 1 entreprise sur 5 est mal classée. La régression logistique fait mieux (99,4 %).
- Le profil a été calculé par k-means à partir de ces mêmes variables : la précision mesure la capacité à reproduire le clustering, pas à prédire un comportement de l'entreprise.
- Si le clustering est refait, l'arbre doit être réentraîné.
