#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lecture robuste d'un CSV hétérogène et export d'un aperçu JSON.
- Essaye plusieurs encodages (utf-8, latin-1, cp1252).
- Écrit un extrait des premières lignes pour contrôle rapide.
"""

import os
import json
from datetime import date
from typing import Dict, Any

import pandas as pd


def read_csv_robust(path: str):
    encodings = ["utf-8", "latin-1", "cp1252"]
    last_err = None
    for enc in encodings:
        try:
            return pd.read_csv(path, encoding=enc)
        except Exception as e:
            last_err = e
    raise RuntimeError(f"Impossible de lire le CSV avec {encodings}: {last_err}")


def csv_preview(csv_path: str, outdir: str = "data/raw", n: int = 10) -> Dict[str, Any]:
    df = read_csv_robust(csv_path)
    preview = df.head(n).to_dict(orient="records")
    today = date.today().isoformat()
    out_path = os.path.join(outdir, f"csv_preview_{today}.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(preview, f, ensure_ascii=False, indent=2)
    return {"path": out_path, "rows": len(df), "columns": list(df.columns)}