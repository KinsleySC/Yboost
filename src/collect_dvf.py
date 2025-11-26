#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Collecteur DVF (exemple générique)
- Adaptez BASE_URL et les noms de paramètres selon la documentation officielle.
- Retourne le chemin du fichier JSON écrit et un compte approximatif d'items si possible.
"""

import os
import json
from datetime import date
from typing import Dict, Any

import requests


BASE_URL = "https://exemple.api/dvf"  # À remplacer par l'endpoint réel


def _save_json(obj: Any, path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)


def _guess_count(obj: Any) -> int:
    if isinstance(obj, list):
        return len(obj)
    if isinstance(obj, dict):
        for k in ("results", "records", "data", "items"):
            v = obj.get(k)
            if isinstance(v, list):
                return len(v)
    return -1


def collect_dvf(code_commune: str, start: str, end: str, limit: int = 50, base_url: str = None, outdir: str = "data/raw") -> Dict[str, Any]:
    url = (base_url or BASE_URL)
    params = {
        "code_commune": code_commune,
        "date_mutation_start": start,
        "date_mutation_end": end,
        "limit": limit
    }
    r = requests.get(url, params=params, timeout=20)
    r.raise_for_status()
    try:
        payload = r.json()
    except ValueError:
        payload = {"error": "Response not JSON", "text": r.text[:500]}

    today = date.today().isoformat()
    out_path = os.path.join(outdir, f"dvf_{code_commune}_{today}.json")
    _save_json(payload, out_path)
    return {"path": out_path, "count": _guess_count(payload), "status": r.status_code, "url": r.url}