# Description des profils d'entreprises (k-means)

Ce dossier décrit les profils obtenus par k-means sur les 106 086 entreprises de la base prospects, pour 4 puis 5 groupes.

## Contenu

| Élément | Rôle |
|---|---|
| `k_mean_4.ipynb` | Description des profils pour k = 4 |
| `k_mean_5.ipynb` | Description des profils pour k = 5 |
| `profils_description_k4.csv`, `profils_description_k5.csv` | Tableaux de synthèse : médianes et modalités dominantes par profil |
| `figures_k4/`, `figures_k5/` | Carte de chaleur, distributions et histogrammes |

## Exécution

1. Dans `../typologie.ipynb`, exécuter le chargement, la préparation des variables, puis la cellule de la section 9. Elle crée `../out_typologie/resultat_k4.csv` et `resultat_k5.csv`.
2. Exécuter `k_mean_4.ipynb` ou `k_mean_5.ipynb` depuis ce dossier (les chemins sont relatifs).

Bibliothèques nécessaires : `numpy`, `pandas`, `matplotlib`, `seaborn`, `scikit-learn`.

## Résumé des profils

Les valeurs citées sont des médianes ou des modalités les plus fréquentes. Les numéros de profil sont propres à chaque valeur de k : le profil 1 pour k = 4 n'est pas le profil 1 pour k = 5.

### k = 4

| Profil | Part | Traits principaux |
|---|---|---|
| 1 | 36,6 % | Ratio de bénéfice (4,97) et endettement (0,48) les plus élevés ; construction en tête (15,7 %) |
| 2 | 19,2 % | Entreprises les plus jeunes (10 ans) ; SARL à 66,2 % ; services et immobilier en tête |
| 3 | 20,1 % | Grandes entreprises (effectif 57) et exportatrices ; SAS à 59,9 % ; actionnaire principal de type entreprise |
| 4 | 24,1 % | Évolution du bénéfice négative (-0,27), ratio de bénéfice faible (0,94) ; risque le plus fréquent 8-10 ; commerce en tête |

### k = 5

| Profil | Part | Traits principaux |
|---|---|---|
| 1 | 16,4 % | Plus forte évolution du bénéfice (1,36) ; évolution du risque de 1 |
| 2 | 25,3 % | Évolution du bénéfice négative (-0,12), ratio de bénéfice faible (1,18) ; risque 8-10 ; commerce en tête |
| 3 | 34,2 % | Ratio de bénéfice (5,08) et endettement (0,49) les plus élevés ; 22 ans |
| 4 | 4,7 % | Effectif en hausse (évolution 1,48) ; entreprises les plus jeunes (12 ans) ; services et immobilier en tête |
| 5 | 19,4 % | Grandes entreprises (effectif 58) et exportatrices ; SAS à 60,3 % ; actionnaire principal de type entreprise |

## Taux de rendez-vous

Part des entreprises de chaque profil ayant accepté un rendez-vous (`rdv` = 1). Taux global : 10,31 %. `rdv` n'a pas servi à construire les profils.

| Profil | k = 4 | k = 5 |
|---|---|---|
| 1 | 10,13 % | 10,89 % |
| 2 | **12,48 %** | **12,24 %** |
| 3 | 6,58 % | 10,43 % |
| 4 | 11,95 % | 12,00 % |
| 5 | - | 6,64 % |

Dans les deux cas, les grandes entreprises exportatrices (profil 3 pour k = 4, profil 5 pour k = 5) acceptent le moins.

## Répartition des rendez-vous acceptés

Rendez-vous acceptés du profil / total des rendez-vous acceptés (10 933). Chaque colonne totalise environ 100 %.

| Profil | k = 4 | k = 5 |
|---|---|---|
| 1 | 35,96 % | 17,37 % |
| 2 | 23,26 % | 30,11 % |
| 3 | 12,84 % | 34,58 % |
| 4 | 27,94 % | 5,45 % |
| 5 | - | 12,49 % |

Cette part dépend de la taille du profil : un grand profil peut réunir beaucoup de rendez-vous sans avoir le meilleur taux.

## Répartition géographique

Un histogramme par profil, en nombre de prospects puis en % du profil :

- par département : `histogramme_dept_nombre.png` et `histogramme_dept_pourcent.png` ;
- par code régional (`code_cr`) : `histogramme_code_cr_nombre.png` et `histogramme_code_cr_pourcent.png`.

Ces fichiers sont dans `figures_k4/` et `figures_k5/`. `dept` et `code_cr` n'ont pas servi à construire les profils.

## Barres empilées à 100 %

- `empile_code_cr.png` : caisses régionales dans chaque profil ;
- `empile_dept.png` : 10 départements les plus fréquents et « Autres » dans chaque profil ;
- `empile_dept_complet.png` : part de chaque profil dans chaque département ;
- `empile_rdv.png` : rendez-vous acceptés ou non dans chaque profil.

## Distribution des catégories

Barres empilées à 100 %, une par profil : `empile_risque.png`, `empile_chgt_dir.png`, `empile_type_com.png`, `empile_actionnaire.png`, `empile_forme_jur_simpl.png`, `empile_activite.png`. Au-delà de 12 modalités, les plus rares sont regroupées dans « Modalités rares ».

Les six diagrammes sont réunis dans `empile_toutes_categories.png`.

## Limite

La séparation entre les groupes est faible (score de silhouette de 0,10 à 0,15 selon k). Les profils indiquent des tendances, pas des catégories nettement distinctes.
