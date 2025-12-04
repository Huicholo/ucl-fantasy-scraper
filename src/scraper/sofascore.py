import requests
import pandas as pd
from pathlib import Path

# Endpoint oficial para Champions League (Sofascore Competition ID: 7)
UCL_TEAMS_URL = "https://api.sofascore.com/api/v1/unique-tournament/7/season/52186/teams"

# Endpoint para plantilla de un equipo
TEAM_SQUAD_URL = "https://api.sofascore.com/api/v1/team/{team_id}/players"


def get_ucl_teams():
    """Obtiene todos los equipos de Champions League 2024/25."""
    r = requests.get(UCL_TEAMS_URL)
    r.raise_for_status()

    teams = r.json().get("teams", [])
    df = pd.DataFrame([{
        "team_id": t["id"],
        "name": t["name"],
        "country": t.get("country", {}).get("name")
    } for t in teams])

    return df


def get_team_players(team_id):
    """Obtiene la plantilla completa de un equipo."""
    url = TEAM_SQUAD_URL.format(team_id=team_id)
    r = requests.get(url)
    r.raise_for_status()

    players = r.json().get("players", [])
    df = pd.DataFrame([{
        "player_id": p["player"]["id"],
        "player_name": p["player"]["name"],
        "position": p["player"].get("position"),
        "market_value": p["player"].get("marketValue"),
        "team_id": team_id
    } for p in players])

    return df


def build_players_master():
    """Crea el CSV con todos los jugadores de todos los equipos UCL."""
    print("Obteniendo equipos UCL...")
    teams_df = get_ucl_teams()

    all_players = []

    for idx, row in teams_df.iterrows():
        print(f"   → {row['name']}")
        squad_df = get_team_players(row["team_id"])
        all_players.append(squad_df)

    final_df = pd.concat(all_players, ignore_index=True)

    # Guardar
    output_path = Path("data/raw/players_master.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    final_df.to_csv(output_path, index=False, encoding="utf-8")

    print(f"\n✔ Archivo generado: {output_path}")

    return final_df
