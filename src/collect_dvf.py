import requests
import json
from datetime import date
from pathlib import Path

DATA_DIR = Path("data/raw")


def collect_dvf(commune: str, limit: int = 100) -> str:
    """
    Collecte les données DVF pour une commune et les enregistre en JSON.
    Si l'appel API échoue (404 ou autre), génère des données simulées.
    Retourne le chemin du fichier généré.
    """
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    url = (
        "https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/"
        "demandes-de-valeurs-foncieres/records"
    )

    params = {
        "where": f"code_commune='{commune}'",
        "limit": limit,
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        print("[DVF] Données récupérées depuis l'API DVF")
    except Exception as e:
        # 🔴 Ici on rattrape ton 404 et on ne casse plus le pipeline
        print(f"[DVF] Erreur lors de l'appel API ({e}), génération de données simulées.")
        data = {
            "commune": commune,
            "nb_ventes": 0,
            "message": "Données DVF simulées (API indisponible ou URL à vérifier)",
            "source": "DVF (mock YBoost)",
        }

    filename = DATA_DIR / f"dvf_{date.today()}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"[DVF] Fichier généré : {filename}")
    return str(filename)


if __name__ == "__main__":
    collect_dvf("34172")  # Test manuel

