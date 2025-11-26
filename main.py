#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
from typing import List

from src.collect_dvf import collect_dvf
from src.collect_insee import collect_insee
from src.collect_csv import csv_preview


def main():
    p = argparse.ArgumentParser(description="YBoost J2 — Orchestrateur multi-sources")
    p.add_argument("--source", choices=["dvf", "insee", "csv"], required=True, help="Source de collecte")
    # DVF
    p.add_argument("--communes", nargs="+", help="Codes communes (ex. 34172 75056)")
    p.add_argument("--start", help="Date début YYYY-MM-DD (DVF)")
    p.add_argument("--end", help="Date fin YYYY-MM-DD (DVF)")
    p.add_argument("--limit", type=int, default=50, help="Limite DVF")
    p.add_argument("--dvf-base-url", default=None, help="URL DVF (option)")
    # INSEE
    p.add_argument("--indicateur", help="Code/nom d'indicateur (INSEE)")
    p.add_argument("--annee_min", help="Année min (INSEE)")
    p.add_argument("--annee_max", help="Année max (INSEE)")
    p.add_argument("--zones", nargs="+", help="Codes zone INSEE (ex. 34 75)")
    p.add_argument("--token", default=None, help="Token INSEE (option)")
    p.add_argument("--insee-base-url", default=None, help="URL INSEE (option)")
    # CSV
    p.add_argument("--csv-path", default=None, help="Chemin vers un CSV (bonus)")

    args = p.parse_args()

    if args.source == "dvf":
        if not (args.communes and args.start and args.end):
            raise SystemExit("DVF: --communes --start --end requis")
        for c in args.communes:
            out = collect_dvf(c, args.start, args.end, limit=args.limit, base_url=args.dvf_base_url or None)
            print(out)
    elif args.source == "insee":
        if not (args.indicateur and args.annee_min and args.annee_max and args.zones):
            raise SystemExit("INSEE: --indicateur --annee_min --annee_max --zones requis")
        out = collect_insee(args.indicateur, args.annee_min, args.annee_max, args.zones, token=args.token, base_url=args.insee_base_url or None)
        print(out)
    else:
        if not args.csv_path:
            raise SystemExit("CSV: --csv-path requis")
        out = csv_preview(args.csv_path)
        print(out)


if __name__ == "__main__":
    main()