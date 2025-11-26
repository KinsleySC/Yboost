#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Collecteur INSEE (exemple générique)
Remarques :
- De nombreuses API INSEE nécessitent un token (OAuth2). Passez-le via `token` (Authorization: Bearer ...).
- Adaptez BASE_URL, le schéma des paramètres et la normalisation de la réponse selon l'API ciblée (BDM, géo, etc.).
"""

import os
import json
from datetime import date
from typing import Dict, Any, List
from pathlib import Path

import requests


BASE_URL = "https://exemple.api/insee"  # Placeholder — à remplacer par l'endpoint réel
DATA_DIR = Path("data/raw")

INSEE_API_URL = "https://api.insee.fr/metadonnees/V1/geo/commune"


def _save_json(obj: Any, path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)


def _normalize(obj: Any) -> List[Dict[str, Any]]:
    if isinstance(obj, list):
        return obj
    if isinstance(obj, dict):
        for k in ("results", "records", "series", "data", "items", "value"):
            v = obj.get(k)
            if isinstance(v, list):
                return v
    return []


def collect_insee(indicateur: str, annee_min: str, annee_max: str, zones: List[str], token: str = None, base_url: str = None, outdir: str = "data/raw") -> Dict[str, Any]:
    url = (base_url or BASE_URL)
    headers = {"Authorization": f"Bearer {token}"} if token else {}

    aggregated = []
    for z in zones:
        params = {
            "indicateur": indicateur,
            "annee_min": annee_min,
            "annee_max": annee_max,
            "zone": z
        }
        r = requests.get(url, params=params, headers=headers, timeout=20)
        r.raise_for_status()
        try:
            payload = r.json()
        except ValueError:
            payload = {"zone": z, "error": "Response not JSON", "text": r.text[:500]}
        norm = _normalize(payload)
        if norm:
            for row in norm:
                if isinstance(row, dict):
                    row["_zone"] = z
                    aggregated.append(row)
        else:
            aggregated.append({"_zone": z, "_raw": payload})

    today = date.today().isoformat()
    out_path = os.path.join(outdir, f"insee_{indicateur}_{annee_min}-{annee_max}_{today}.json")
    _save_json(aggregated, out_path)
    return {"path": out_path, "count": len(aggregated), "url": url}