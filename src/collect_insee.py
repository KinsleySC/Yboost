import json
from datetime import date
from pathlib import Path

DATA_DIR = Path("data/raw")


def collect_insee(commune: str) -> str:
    """
    Génère des données INSEE simulées pour une commune
    et les enregistre en JSON.
    Retourne le chemin du fichier généré.
    """
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Données simulées (tu pourras remplacer par un vrai appel API plus tard)
    data = {
        "commune": commune,
        "population": 295000,
        "revenu_median": 21000,
        "source": "INSEE (données simulées pour YBoost)"
    }

    filename = DATA_DIR / f"insee_{date.today()}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"[INSEE] Fichier généré : {filename}")
    return str(filename)


if __name__ == "__main__":
    collect_insee("34172")
