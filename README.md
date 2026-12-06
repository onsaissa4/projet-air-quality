# Qualité de l'air : prédiction du benzène et profilage de la pollution

Projet Machine Learning réalisé par : Ons AISSA et Ranime GHARBI.

## 1. Objectif
Estimer la concentration de **benzène C6H6(GT)** à partir de capteurs et de variables temporelles (régression), et identifier des **profils de pollution** par K-Means.

## 2. Données
UCI Machine Learning Repository, *Air Quality Dataset* : https://archive.ics.uci.edu/dataset/360/air+quality (DOI 10.24432/C59K5F). Les valeurs -200 sont converties en valeurs manquantes. Les données ne sont **pas** dans Git : elles se téléchargent par script (voir installation).

## 3. Structure
- `data/` : données brutes et fichiers générés (non versionnés)
- `notebooks/` : les 4 notebooks
- `scripts/download_data.py` : téléchargement du jeu de données
- `report/` : rapport (`main.tex`, PDF) et figures

## 4. Installation (Windows)
```
git clone https://github.com/onsaissa4/projet-air-quality.git
cd projet-air-quality
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python scripts/download_data.py
cd notebooks
jupyter lab
```

## 5. Ordre d'exécution
Pour chaque notebook : *Restart Kernel and Run All*, dans cet ordre. Lancez Jupyter depuis `notebooks/` (comme dans la commande d'installation) afin que les chemins relatifs `../data/` pointent vers le dossier `data/` du projet.

1. `01_data_prep.ipynb` : nettoyage, exploration, découpage chronologique
2. `02_kmeans.ipynb` : K-Means et métriques de clustering
3. `03_supervised.ipynb` : baseline et 5 modèles de régression (génère les prédictions)
4. `04_comparison_demo.ipynb` : comparaison, analyse des erreurs, ablation, démo

## 6. Paramètres
- Graine aléatoire : `random_state = 42`
- Découpage chronologique : train 6 293 / validation 1 348 / test 1 350 (mars 2004 à avril 2005)
- Cible : C6H6(GT) ; variables : capteurs PT08 (sans PT08.S2), T, RH, AH, heure, jour de la semaine, mois
- **PT08.S2(NMHC) exclu** de la comparaison principale : quasi identique à la cible (R² ≈ 0,9999 avec lui contre ≈ 0,69 sans)
- Réglage : `GridSearchCV` avec `TimeSeriesSplit` (5 plis) sur le train, métrique MAE
- Hyperparamètres retenus :
  - Decision Tree : `max_depth=12`, `min_samples_leaf=5`, `min_samples_split=2`
  - KNN : `n_neighbors=10`, `p=1`, `weights=distance`
  - SVR : `C=10`, `epsilon=0.5`, `gamma=0.01`
  - Random Forest : `n_estimators=100`, `max_depth=None`, `max_features=0.5`, `min_samples_leaf=1`
  - XGBoost : `n_estimators=500`, `max_depth=3`, `learning_rate=0.1`, `subsample=1.0`
- K-Means : K = 2 (voir notebook 02)

## 7. Résultats clés (jeu de test)

| Modèle | MAE | RMSE | R² |
|---|---|---|---|
| Baseline moyenne | 5,86 | 6,81 | -0,26 |
| Baseline régression linéaire | 8,37 | 8,55 | -0,98 |
| Decision Tree | 4,16 | 4,91 | 0,35 |
| KNN | 1,81 | 2,24 | 0,86 |
| SVR | 3,45 | 3,87 | 0,59 |
| Random Forest | 3,71 | 4,26 | 0,51 |
| XGBoost | 1,58 | 2,30 | 0,86 |

- KNN et XGBoost sont les meilleurs ; XGBoost prédit environ 20 fois plus vite que KNN.
- Tous les modèles sur-estiment le benzène sur le test (dérive saisonnière, une seule année de données).
- K-Means (K = 2) est évalué séparément : silhouette 0,57 (train), 0,48 (validation et test).
- Ablation de `Mois` : améliore SVR (R² test 0,59 → 0,79), dégrade XGBoost et KNN.
- Les erreurs absolues se concentrent dans les épisodes de forte pollution (cluster 1), mais l'erreur relative est plus forte quand la pollution est faible (cluster 0).

## 8. Démonstration
La section 5 du notebook `04_comparison_demo.ipynb` propose des curseurs (`ipywidgets`) pour estimer le benzène à partir de nouvelles mesures.

## 9. Limites
Une seule année de données (la saisonnalité ne peut pas être séparée d'une mémorisation du calendrier). Le jeu de test a été utilisé deux fois (évaluation finale, puis ablation de `Mois` a posteriori, sans réglage supplémentaire).