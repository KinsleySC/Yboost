import argparse, json, os
from src.setup_database import init_db, DB_PATH
from src.db_utils import parse_dvf_items, parse_insee_items, insert_dvf_iter, insert_insee_iter

def load_json(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def main():
    p = argparse.ArgumentParser(description="YBoost J3 — Ingestion SQLite (idempotence + upsert)")
    p.add_argument("--init-db", action="store_true", help="Créer le schéma si nécessaire")
    p.add_argument("--dvf-json", nargs="+", help="Chemin(s) JSON DVF à ingérer")
    p.add_argument("--insee-json", nargs="+", help="Chemin(s) JSON INSEE à ingérer")
    p.add_argument("--mode", choices=["ignore","upsert"], default="ignore", help="ignore=INSERT OR IGNORE ; upsert=ON CONFLICT DO UPDATE")
    args = p.parse_args()

    if args.init_db:
        init_db()

    total_dvf = total_insee = 0

    if args.dvf_json:
        for path in args.dvf_json:
            payload = load_json(path)
            items = list(parse_dvf_items(payload))
            n = insert_dvf_iter(DB_PATH, items, mode=args.mode)
            total_dvf += max(n, 0)
            print(f"[DVF] {path} → {n} lignes traitées (mode={args.mode})")

    if args.insee_json:
        for path in args.insee_json:
            payload = load_json(path)
            # Option: détecter indicateur/zone dans le payload ou passer en argument ; ici on laisse None
            rows = list(parse_insee_items(payload))
            n = insert_insee_iter(DB_PATH, rows, mode=args.mode)
            total_insee += max(n, 0)
            print(f"[INSEE] {path} → {n} lignes traitées (mode={args.mode})")

    print(f"Terminé. Totaux → DVF: {total_dvf} | INSEE: {total_insee}")

if __name__ == "__main__":
    main()
