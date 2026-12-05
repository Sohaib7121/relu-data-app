import json
import os
import urllib.error
import urllib.request
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

DATASETS = {
    "disney": {
        "file": DATA_DIR / "disney_results.csv",
        "table": "disney_cruises",
    },
    "ingredients": {
        "file": DATA_DIR / "ingredients_results.csv",
        "table": "ingredients_companies",
    },
}

ANSWERS_PATH = DATA_DIR / "answers.json"


def load_answers():
    with ANSWERS_PATH.open(encoding="utf-8") as handle:
        return json.load(handle)


def dataset_path(name):
    return DATASETS[name]["file"]


def _supabase_configured():
    return bool(os.environ.get("SUPABASE_URL") and os.environ.get("SUPABASE_KEY"))


def _load_from_supabase(table_name):
    base = os.environ["SUPABASE_URL"].rstrip("/")
    key = os.environ["SUPABASE_KEY"]
    request = urllib.request.Request(
        f"{base}/rest/v1/{table_name}?select=*",
        headers={
            "apikey": key,
            "Authorization": f"Bearer {key}",
            "Accept": "application/json",
        },
        method="GET",
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        payload = json.loads(response.read().decode("utf-8"))
    frame = pd.DataFrame(payload)
    if frame.empty:
        raise ValueError("empty supabase table")
    return frame


def _load_from_csv(name):
    return pd.read_csv(DATASETS[name]["file"])


def load_dataset(name):
    if name not in DATASETS:
        raise KeyError(name)
    if _supabase_configured():
        try:
            return _load_from_supabase(DATASETS[name]["table"])
        except (
            urllib.error.URLError,
            urllib.error.HTTPError,
            TimeoutError,
            ValueError,
            json.JSONDecodeError,
            KeyError,
        ):
            return _load_from_csv(name)
    return _load_from_csv(name)
