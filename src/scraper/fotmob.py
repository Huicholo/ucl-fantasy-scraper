"""Scraper minimal para FotMob (skeleton).
En muchos casos FotMob entrega JSONs via endpoints internos o requiere Selenium.
"""
import requests
from pathlib import Path
import yaml


cfg = yaml.safe_load(Path('config/params.yaml').read_text())
BASE = cfg.get('fotmob_base_url')




def get_player_matches_fotmob(player_id: str, n_matches: int=10) -> list:
# placeholder: implementar request / parsing real según inspección.
return []