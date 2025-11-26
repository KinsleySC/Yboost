# YBoost — Jour 2 : Diversification & structuration

## Objectifs
1. Structurer le projet (modules `/src`, orchestration `main.py`, `requirements.txt`).
2. Ajouter une seconde source **INSEE** en plus de **DVF** (Jour 1).
3. (Bonus) Lire un **CSV** hétérogène (encodage non-UTF‑8) et en produire un aperçu JSON.

## Arborescence cible
```
yboost-immobilier/
├─ src/
│  ├─ collect_dvf.py
│  ├─ collect_insee.py
│  └─ collect_csv.py
├─ data/
│  └─ raw/
├─ main.py
├─ requirements.txt
└─ slides/
```

## Installation rapide
```
python -m pip install -r requirements.txt
```

## Commandes d'exemple
### DVF (exemple générique — adapter l'URL réelle et les paramètres suivant la doc)
```
python main.py --source dvf --communes 34172 75005 --start 2015-01-01 --end 2018-06-30 --limit 50
```
Crée des fichiers `data/raw/dvf_<code>_{today}.json`.

### INSEE (exemple générique — nécessite souvent un token : `--token VOTRE_TOKEN`)
```
python main.py --source insee --indicateur POP --annee_min 2015 --annee_max 2020 --zones 34 75 --token <OPTIONNEL>
```
Crée un fichier `data/raw/insee_<indicateur>_<periode>_{today}.json`.

### CSV (bonus)
```
python main.py --source csv --csv-path data/raw/externe.csv
```
Crée `data/raw/csv_preview_{today}.json`.

## Livrables attendus (fin J2)
- `src/collect_dvf.py` refactorisé + `src/collect_insee.py` opérationnel.
- `main.py` qui orchestre DVF/INSEE/CSV via `--source`.
- 2 jeux JSON distincts produits aujourd’hui.
- (Bonus) `csv_preview_*.json` généré sans crash (encodage géré).