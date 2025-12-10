import os, sqlite3

DB_PATH = os.path.join("db", "immobilier.db")

DDL = [
    # Table brute DVF
    '''
    CREATE TABLE IF NOT EXISTS raw_dvf (
      id_mutation         TEXT NOT NULL,
      date_mutation       TEXT,
      nature_mutation     TEXT,
      valeur_fonciere     REAL,
      code_postal         TEXT,
      code_commune        TEXT,
      nom_commune         TEXT,
      type_local          TEXT,
      surface_reelle_bati REAL,
      nombre_pieces       INTEGER,
      surface_terrain     REAL,
      CONSTRAINT uq_dvf UNIQUE (id_mutation, code_commune, date_mutation)
    );
    ''',
    # Table brute INSEE
    '''
    CREATE TABLE IF NOT EXISTS raw_insee (
      indicateur   TEXT NOT NULL,
      zone         TEXT NOT NULL,
      annee        INTEGER NOT NULL,
      valeur       REAL,
      CONSTRAINT uq_insee UNIQUE (indicateur, zone, annee)
    );
    ''',
    # Index utiles (optionnels)
    'CREATE INDEX IF NOT EXISTS idx_dvf_commune ON raw_dvf(code_commune);',
    'CREATE INDEX IF NOT EXISTS idx_insee_zone ON raw_insee(zone);'
]

def init_db():
    os.makedirs("db", exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.cursor()
        for stmt in DDL:
            cur.execute(stmt)
        conn.commit()
    print(f"OK: {DB_PATH} initialisée.")

if __name__ == "__main__":
    init_db()
