# Prédiction du rendez-vous

## Objectif

Estimer quelles entreprises acceptent un rendez-vous (`rdv` = 1), à partir de leurs caractéristiques et de leur profil (k-means à 4 groupes, `../out_typologie/resultat_k4.csv`).

## Contenu

| Fichier | Rôle |
|---|---|
| `prediction_rdv.ipynb` | Comparaison, évaluation, ciblage, interprétation |
| `preparation.py` | Préparation des variables, nécessaire pour recharger le modèle |
| `modele_rdv.joblib` | Modèle retenu |
| `comparaison_modeles.csv` | Validation croisée de tous les essais |
| `evaluation_test.png` | Matrice de confusion et courbe ROC |
| `ciblage.csv`, `courbe_gain.png` | Rendez-vous obtenus selon la part contactée |
| `arbre_rdv.png`, `regles_arbre.txt` | Arbre de décision de profondeur 4 |
| `coefficients_logistique.csv` / `.png` | Effet des variables |
| `scores_test.csv` | Score de chaque entreprise du jeu de test |

## Méthode

- 106 086 entreprises, dont 10,31 % avec rendez-vous ; 80 % pour l'entraînement et 20 % pour le test (découpage stratifié).
- Deux modèles interprétables : arbre de décision et régression logistique, avec `class_weight="balanced"`.
- Quatre jeux de variables : profil seul ; variables de l'entreprise ; variables + profil ; variables + profil + géographie (`code_cr`, `dept`).
- Choix sur l'AUC en validation croisée à 5 plis (0,5 = hasard, 1 = parfait).

## Résultats (AUC en validation croisée)

| Variables | Meilleur arbre | Régression logistique |
|---|---|---|
| Profil seul | 0,559 | 0,559 |
| Variables sans profil | 0,613 | 0,620 |
| Variables + profil | 0,614 | 0,619 |
| Variables + profil + géographie | 0,616 | **0,628** |

Modèle retenu : **régression logistique avec variables, profil et géographie**. AUC sur le test : **0,625**.

Avec le seuil par défaut, le modèle repère 58 % des rendez-vous, mais seulement 14 % des entreprises qu'il désigne acceptent réellement.

## Ciblage (jeu de test)

| Entreprises contactées | Taux de rendez-vous | Part des rendez-vous obtenus |
|---|---|---|
| 10 % les mieux notées | 20,2 % | 19,6 % |
| 20 % | 16,9 % | 32,7 % |
| 30 % | 15,4 % | 44,9 % |
| 50 % | 13,5 % | 65,3 % |

En contactant les 10 % les mieux notées, le taux de rendez-vous est presque doublé par rapport à la moyenne (10,3 %). C'est l'usage recommandé du modèle : **classer** les entreprises, pas décider oui ou non pour chacune.

## Apport du profil

Le profil n'améliore pratiquement pas la prédiction (0,620 sans, 0,619 avec, pour la régression logistique). C'est attendu : il est calculé à partir des mêmes variables, il n'apporte donc pas d'information nouvelle. Il reste utile pour décrire les prospects.

## Utilisation

Depuis ce dossier :

```python
import joblib
import pandas as pd
from preparation import variables

modele = joblib.load("modele_rdv.joblib")
entreprises = pd.read_csv("../out_typologie/resultat_k4.csv", encoding="latin-1").head()
print(modele.predict_proba(variables(entreprises))[:, 1])   # scores
```

Le score sert à classer les entreprises. Ce n'est pas la probabilité réelle d'un rendez-vous, à cause de la pondération des classes. Ne charger que des fichiers `.joblib` de confiance.

## Limites

- La prédiction reste faible : les variables disponibles expliquent mal la décision.
- La géographie pèse dans le classement. Le département 48 a un taux de 35 % (161 entreprises), très au-dessus des autres : il faut vérifier s'il s'agit d'un effet local ou d'un effet de campagne avant de s'y fier.
- Le modèle apprend les campagnes passées : il peut ne plus convenir si la manière de prospecter change.
