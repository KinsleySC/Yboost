import json, sqlite3
from typing import Iterable, Dict, Any, List

DB_PATH = "db/immobilier.db"

# ---------- Normalisation / parsing des payloads ----------

def parse_dvf_items(payload: Any) -> Iterable[Dict[str, Any]]:
    items = payload if isinstance(payload, list) else payload.get("results", [])
    for t in items:
        yield {
            "id_mutation":         t.get("id_mutation") or t.get("id") or "",
            "date_mutation":       t.get("date_mutation"),
            "nature_mutation":     t.get("nature_mutation"),
            "valeur_fonciere":     t.get("valeur_fonciere"),
            "code_postal":         t.get("code_postal"),
            "code_commune":        t.get("code_commune"),
            "nom_commune":         t.get("nom_commune"),
            "type_local":          t.get("type_local"),
            "surface_reelle_bati": t.get("surface_reelle_bati"),
            "nombre_pieces":       t.get("nombre_pieces_principales") or t.get("nombre_pieces"),
            "surface_terrain":     t.get("surface_terrain"),
        }

def parse_insee_items(payload: Any, indicateur: str = None, zone: str = None) -> Iterable[Dict[str, Any]]:
    # Accepte list directe ou dict avec 'results'/'data'...
    items = payload if isinstance(payload, list) else payload.get("results", payload.get("data", []))
    for r in items:
        yield {
            "indicateur": indicateur or r.get("indicateur"),
            "zone": zone or r.get("zone"),
            "annee": r.get("annee") or r.get("year"),
            "valeur": r.get("valeur") or r.get("value")
        }

# ---------- Insertions idempotentes / upsert ----------

SQL_INSERT_DVF = """
INSERT OR IGNORE INTO raw_dvf (
  id_mutation, date_mutation, nature_mutation, valeur_fonciere,
  code_postal, code_commune, nom_commune, type_local,
  surface_reelle_bati, nombre_pieces, surface_terrain
) VALUES (
  :id_mutation, :date_mutation, :nature_mutation, :valeur_fonciere,
  :code_postal, :code_commune, :nom_commune, :type_local,
  :surface_reelle_bati, :nombre_pieces, :surface_terrain
);
"""

SQL_UPSERT_DVF = """
INSERT INTO raw_dvf (
  id_mutation, date_mutation, nature_mutation, valeur_fonciere,
  code_postal, code_commune, nom_commune, type_local,
  surface_reelle_bati, nombre_pieces, surface_terrain
) VALUES (
  :id_mutation, :date_mutation, :nature_mutation, :valeur_fonciere,
  :code_postal, :code_commune, :nom_commune, :type_local,
  :surface_reelle_bati, :nombre_pieces, :surface_terrain
)
ON CONFLICT(id_mutation, code_commune, date_mutation) DO UPDATE SET
  valeur_fonciere=excluded.valeur_fonciere,
  surface_reelle_bati=excluded.surface_reelle_bati,
  nombre_pieces=excluded.nombre_pieces,
  surface_terrain=excluded.surface_terrain;
"""

SQL_INSERT_INSEE = """
INSERT OR IGNORE INTO raw_insee (indicateur, zone, annee, valeur)
VALUES (:indicateur, :zone, :annee, :valeur);
"""

SQL_UPSERT_INSEE = """
INSERT INTO raw_insee (indicateur, zone, annee, valeur)
VALUES (:indicateur, :zone, :annee, :valeur)
ON CONFLICT(indicateur, zone, annee) DO UPDATE SET
  valeur=excluded.valeur;
"""

def insert_dvf_iter(db_path: str, items: Iterable[Dict[str, Any]], mode: str = "ignore") -> int:
    sql = SQL_INSERT_DVF if mode != "upsert" else SQL_UPSERT_DVF
    with sqlite3.connect(db_path) as conn:
        cur = conn.cursor()
        cur.executemany(sql, list(items))
        conn.commit()
        return cur.rowcount

def insert_insee_iter(db_path: str, rows: Iterable[Dict[str, Any]], mode: str = "ignore") -> int:
    sql = SQL_INSERT_INSEE if mode != "upsert" else SQL_UPSERT_INSEE
    with sqlite3.connect(db_path) as conn:
        cur = conn.cursor()
        cur.executemany(sql, list(rows))
        conn.commit()
        return cur.rowcount
    