import pandas as pd
from rapidfuzz import fuzz




def fuzzy_merge(df_left: pd.DataFrame, df_right: pd.DataFrame, left_on: str='player_name_norm', right_on: str='player_name_norm', threshold: int=90) -> pd.DataFrame:
# merge básico por fuzzy matching
matches = []
for i, left_name in enumerate(df_left[left_on].unique()):
best = None
best_score = 0
for j, right_name in enumerate(df_right[right_on].unique()):
score = fuzz.ratio(left_name, right_name)
if score > best_score:
best_score = score
best = right_name
if best_score >= threshold:
matches.append((left_name, best, best_score))
# transformar según necesidades
return pd.DataFrame(matches, columns=[left_on, right_on, 'score'])