import pandas as pd
from pathlib import Path




def normalize_player_name(name: str) -> str:
# normalización básica
import unicodedata
n = name.lower().strip()
n = ''.join(c for c in unicodedata.normalize('NFD', n) if unicodedata.category(c) != 'Mn')
return n




def clean_raw_matches(df: pd.DataFrame) -> pd.DataFrame:
# ejemplos de limpieza: fechas, casting, campos nulos
df = df.copy()
df['date'] = pd.to_datetime(df['date'], errors='coerce')
numeric_cols = ['rating','goals','assists','minutes']
for c in numeric_cols:
if c in df.columns:
df[c] = pd.to_numeric(df[c], errors='coerce')
df['player_name_norm'] = df['player_name'].apply(normalize_player_name)
return df