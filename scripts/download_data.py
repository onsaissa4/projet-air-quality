"""Télécharge le jeu de données UCI Air Quality dans data/AirQualityUCI.csv.

Source : UCI Machine Learning Repository, Air Quality Dataset
https://archive.ics.uci.edu/dataset/360/air+quality (DOI 10.24432/C59K5F)
Usage (depuis la racine du projet) : python scripts/download_data.py
"""
import io
import sys
import urllib.request
import zipfile
from pathlib import Path

URL = "https://archive.ics.uci.edu/static/public/360/air+quality.zip"
CIBLE = Path(__file__).resolve().parent.parent / "data" / "AirQualityUCI.csv"

if CIBLE.exists():
    print(f"Déjà présent : {CIBLE}")
    sys.exit(0)

CIBLE.parent.mkdir(exist_ok=True)
print("Téléchargement depuis UCI...")
try:
    with urllib.request.urlopen(URL, timeout=60) as r:
        contenu = r.read()
    with zipfile.ZipFile(io.BytesIO(contenu)) as z:
        nom = next(n for n in z.namelist() if n.endswith("AirQualityUCI.csv"))
        CIBLE.write_bytes(z.read(nom))
except Exception as e:
    sys.exit(
        f"Échec ({e}). Téléchargez l'archive à la main sur "
        "https://archive.ics.uci.edu/dataset/360/air+quality "
        f"et placez AirQualityUCI.csv dans {CIBLE.parent}"
    )
print(f"OK : {CIBLE}")