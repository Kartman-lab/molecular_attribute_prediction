# Prediction Moléculaire

## 🔬 Description

Prédiction moléculaire est un mini-projet Python qui permet de :

- Générer et analyser des molécules à partir de leurs chaînes SMILES.
- Calculer des propriétés chimiques de base :
  - Poids moléculaire (`MolWt`)
  - Lipophilie (`MolLogP`)
  - Nombre de donneurs et accepteurs d’hydrogène (`NumHDonors`, `NumHAcceptors`)
- Créer un dataset structuré avec ces propriétés.
- Préparer un pipeline simple de machine learning pour prédire la lipophilie (`MolLogP`) à partir de propriétés moléculaires.

---

## Structure du projet

```bash
molecular_forecaster/
├─ env/
├─ modelisation/
│ ├─ models/
│ │ └─ molecule.py
│ ├─ data/
│ │ ├─ dataset.csv
│ │ └─ dataset.pkl
│ ├─ analysis/
│ │ └─ analyse_molecule.py
│ └─ ml/
│ └─ train_model.py
├─ main.py
└─ README.md
```

---

## Prérequis

- Python 3.9+  
- Bibliothèques Python :  
```bash
pip install rdkit-pypi pandas scikit-learn matplotlib
```

## Fonctionnalités principales

### Génération de molécules
- À partir de SMILES ou de façon aléatoire.
- Chaque molécule est représentée par un objet `Molecule` avec ses propriétés calculées.

### Extraction de données
- Création d’un `DataFrame` Pandas avec les colonnes :
  - `name`
  - `smiles`
  - `MolWt`
  - `MolLogP`
  - `NumHDonors`
  - `NumHAcceptors`

### Sauvegarde du dataset
- Format CSV pour visualisation ou export.
- Format Pickle pour réutilisation en Python.

### Machine Learning
- Séparation features/target :
  - Features (`X`) : `MolWt`, `NumHDonors`, `NumHAcceptors`
  - Target (`y`) : `MolLogP`
- Split train/test pour entraîner et évaluer le modèle.
- Régression linéaire pour prédire la lipophilie.
- Évaluation via métriques `MSE` et `R²`.
