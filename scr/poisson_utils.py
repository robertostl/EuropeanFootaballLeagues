
import numpy as np
import pandas as pd
from scipy.stats import poisson

def simulate_match_goals(lam_home, lam_away, max_goals=10):
    """
    Devuelve la matriz de probabilidades para cada marcador posible (0-0, 0-1, ..., 5-2)
    """
    goal_range = np.arange(0, max_goals + 1)
    home_probs = poisson.pmf(goal_range, lam_home)
    away_probs = poisson.pmf(goal_range, lam_away)

    matrix = np.outer(home_probs, away_probs)
    return pd.DataFrame(matrix, index=goal_range, columns=goal_range)

def match_outcome_probabilities(lam_home, lam_away, max_goals=10):
    """
    Calcula probabilidades de 1X2 y over/under 2.5 a partir de tasas Poisson
    """
    matrix = simulate_match_goals(lam_home, lam_away, max_goals)

    p_home_win = np.tril(matrix, -1).sum()
    p_away_win = np.triu(matrix, 1).sum()
    p_draw = np.trace(matrix)

    p_over25 = matrix.loc[lambda df: df.index + df.columns.values > 2.5].values.sum()
    p_under25 = 1 - p_over25

    return {
        "home_win": p_home_win,
        "draw": p_draw,
        "away_win": p_away_win,
        "over_2.5": p_over25,
        "under_2.5": p_under25
    }

def expected_goals_from_elo(elo_attack_home, elo_defense_away, base_rate=1.35):
    """
    Cálculo de goles esperados a partir de ratings ELO
    """
    return base_rate * (elo_attack_home / elo_defense_away)
