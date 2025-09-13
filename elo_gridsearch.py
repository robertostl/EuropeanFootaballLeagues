
import numpy as np
import pandas as pd
from sklearn.metrics import mean_squared_error
from elo_utils import initialize_elo_teams, process_elo_over_season
from poisson_utils import expected_goals_from_elo

def evaluate_elo_params(df, base_rating, k_attack, k_defense, base_rate=1.35):
    teams = sorted(set(df["HomeTeam"].unique()) | set(df["AwayTeam"].unique()))
    elo_attack, elo_defense = initialize_elo_teams(teams, base_rating=base_rating)

    predictions_home = []
    predictions_away = []
    actuals_home = []
    actuals_away = []

    for _, row in df.iterrows():
        home = row["HomeTeam"]
        away = row["AwayTeam"]
        gh = row["FTHG"]
        ga = row["FTAG"]

        # Predecir antes de actualizar ELO
        lam_home = expected_goals_from_elo(elo_attack[home], elo_defense[away], base_rate)
        lam_away = expected_goals_from_elo(elo_attack[away], elo_defense[home], base_rate)

        predictions_home.append(lam_home)
        predictions_away.append(lam_away)
        actuals_home.append(gh)
        actuals_away.append(ga)

        # Actualizar ELO después del partido
        from elo_utils import update_match_elo
        update_match_elo(home, away, gh, ga, elo_attack, elo_defense,
                         k_attack=k_attack, k_defense=k_defense, base_rate=base_rate)

    mse_home = mean_squared_error(actuals_home, predictions_home)
    mse_away = mean_squared_error(actuals_away, predictions_away)
    mse_total = (mse_home + mse_away) / 2
    return mse_total

def grid_search_elo(df, base_rating_list, k_attack_list, k_defense_list, base_rate=1.35):
    results = []

    for base_rating in base_rating_list:
        for k_attack in k_attack_list:
            for k_defense in k_defense_list:
                mse = evaluate_elo_params(
                    df.copy(),
                    base_rating=base_rating,
                    k_attack=k_attack,
                    k_defense=k_defense,
                    base_rate=base_rate
                )
                results.append({
                    "base_rating": base_rating,
                    "k_attack": k_attack,
                    "k_defense": k_defense,
                    "mse": mse
                })
                print(f"Tested: base_rating={base_rating}, k_att={k_attack}, k_def={k_defense} -> MSE={mse:.4f}")

    results_df = pd.DataFrame(results)
    best_params = results_df.sort_values("mse").iloc[0]
    print("\nMejores parámetros encontrados:")
    print(best_params)
    return results_df, best_params
