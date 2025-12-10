# YBoost — Jour 3 : Du fichier plat à la base relationnelle (SQLite)

## Objectifs pédagogiques
- Expliquer les limites des fichiers plats (CSV/JSON) vs. BD relationnelle.
- Comprendre table, colonne, type, clé primaire et contrainte UNIQUE.
- Concevoir et créer un schéma SQLite pour les données brutes DVF/INSEE.
- Insérer des données en Python (sqlite3) via requêtes paramétrées.
- Rendre la collecte **idempotente** (doublons évités) avec `UNIQUE` + `INSERT OR IGNORE` / `UPSERT`.

## Arborescence du kit
yboost_day3_kit/
├─ db/
│ └─ immobilier.db # créé à l'exécution
├─ data/
│ └─ raw/
│ ├─ sample_dvf.json # échantillon pédagogique
│ └─ sample_insee.json # échantillon pédagogique
├─ sql/
│ └─ sanity_queries.sql # requêtes de contrôle
├─ src/
│ ├─ setup_database.py # création du schéma + index
│ ├─ db_utils.py # parse + insert/upsert DVF/INSEE
│ └─ main.py # orchestration J3
├─ slides/
│ └─ Day3_slides.md
├─ checklists/
│ └─ checklist_animateur_J3.md
└─ README.md

## Installation
- Aucune dépendance externe : `sqlite3` est inclus avec Python standard.
- (Optionnel) Créer un venv, mais non requis.

## Commandes d'exemple (J3)
Initialiser la base et le schéma :
python src/setup_database.py

Ingestions depuis JSON (échantillons fournis ou fichiers produits en J1/J2) :


python src/main.py --init-db --dvf-json data/raw/sample_dvf.json
python src/main.py --insee-json data/raw/sample_insee.json

Idempotence (aucun doublon) :
python src/main.py --dvf-json data/raw/sample_dvf.json --mode ignore
python src/main.py --dvf-json data/raw/sample_dvf.json --mode ignore # 2e passage → pas de doublons


UPSERT (mise à jour en cas de conflit sur la clé UNIQUE) :
python src/main.py --insee-json data/raw/sample_insee.json --mode upsert


Requêtes de contrôle : ouvrir `db/immobilier.db` dans DB Browser, ou exécuter les requêtes de `sql/sanity_queries.sql`.

## Résultats attendus (fin J3)
- `db/immobilier.db` avec tables `raw_dvf` et `raw_insee` **peuplées**.
- Ingestion idempotente (doublons évités) ; UPSERT maîtrisé en bonus.
- Compréhension des bénéfices BD vs. fichiers plats.
