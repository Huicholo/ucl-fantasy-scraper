import pandas as pd




def compute_player_aggregates(matches_df: pd.DataFrame) -> pd.DataFrame:
# ejemplo: calcular promedio de rating y totales
agg = matches_df.groupby(['player_id','player_name']).agg(
matches_played=('date','count'),
rating_mean=('rating','mean'),
goals_total=('goals','sum'),
assists_total=('assists','sum')
).reset_index()
return agg




def compute_score(df: pd.DataFrame, weights: dict) -> pd.DataFrame:
df = df.copy()
df['score'] = df['rating_mean'] * weights.get('rating_sofa',0.5) + df['goals_total'] * 0.3 + df['assists_total'] * 0.2
return df.sort_values('score', ascending=False)