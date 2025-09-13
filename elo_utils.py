
import pandas as pd

def initialize_elo_teams(teams, base_rating=1500):
    elo_attack = {team: base_rating for team in teams}
    elo_defense = {team: base_rating for team in teams}
    return elo_attack, elo_defense

def expected_goals_elo(elo_att_home, elo_def_away, base_rate=1.35):
    return base_rate * (elo_att_home / elo_def_away)

def update_elo_rating(elo_dict, team, actual, expected, k=20):
    # Aplica la fórmula de ELO para actualizar el rating ofensivo o defensivo
    elo_dict[team] += k * (actual - expected)

def update_match_elo(
    home_team, away_team, 
    goals_home, goals_away,
    elo_attack, elo_defense,
    k_attack=20, k_defense=20,
    base_rate=1.35
):
    # Actualiza los ratings ofensivos y defensivos tras un partido

    # Calcular expectativas basadas en ELO actual
    expected_home_goals = expected_goals_elo(elo_attack[home_team], elo_defense[away_team], base_rate)
    expected_away_goals = expected_goals_elo(elo_attack[away_team], elo_defense[home_team], base_rate)

    # Actualizar ratings ofensivos
    update_elo_rating(elo_attack, home_team, goals_home, expected_home_goals, k_attack)
    update_elo_rating(elo_attack, away_team, goals_away, expected_away_goals, k_attack)

    # Actualizar ratings defensivos (inverso: menos goles recibidos = mejor defensa)
    update_elo_rating(elo_defense, home_team, expected_away_goals, goals_away, k_defense)
    update_elo_rating(elo_defense, away_team, expected_home_goals, goals_home, k_defense)

def process_elo_over_season(df, elo_attack, elo_defense, base_rate=1.35):
    # Recorre una temporada actualizando los ratings ELO ofensivo y defensivo
    for _, row in df.iterrows():
        home = row["HomeTeam"]
        away = row["AwayTeam"]
        gh = row["FTHG"]
        ga = row["FTAG"]
        update_match_elo(home, away, gh, ga, elo_attack, elo_defense, base_rate=base_rate)
