import argparse
from src.collect_dvf import collect_dvf
from src.collect_insee import collect_insee


def parse_args():
    parser = argparse.ArgumentParser(
        description="Orchestration des collectes DVF / INSEE."
    )
    parser.add_argument(
        "--source",
        nargs="+",
        required=True,
        help="Sources à exécuter (ex: dvf insee)"
    )
    parser.add_argument(
        "--commune",
        required=True,
        help="Code INSEE de la commune (ex: 34172 pour Montpellier)"
    )
    return parser.parse_args()


def main():
    args = parse_args()

    print(f"[MAIN] Lancement avec sources={args.source} commune={args.commune}")

    if "dvf" in args.source:
        print("[MAIN] → Collecte DVF")
        dvf_file = collect_dvf(args.commune)
        print(f"[MAIN] DVF OK : {dvf_file}")

    if "insee" in args.source:
        print("[MAIN] → Collecte INSEE")
        insee_file = collect_insee(args.commune)
        print(f"[MAIN] INSEE OK : {insee_file}")

    print("[MAIN] Pipeline terminé ✅")


if __name__ == "__main__":
    main()
