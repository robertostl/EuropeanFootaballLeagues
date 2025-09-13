
# --- IMPORTS ---
from data_utils import load_match_data, get_unique_teams
from elo_utils import initialize_elo_teams, process_elo_over_season
from poisson_utils import expected_goals_from_elo, match_outcome_probabilities

# --- CARGA DE DATOS ---
file_path = "/content/drive/My Drive/I1/I125.csv"  # Ajusta esta ruta a tu entorno
df = load_match_data(file_path)

# --- PREPARACIÓN DE ELO ---
teams = get_unique_teams(df)
elo_attack, elo_defense = initialize_elo_teams(teams, base_rating=1500)

# --- PROCESAR TEMPORADA ---
process_elo_over_season(df, elo_attack, elo_defense)

# --- SELECCIONAR PARTIDO A PREDECIR ---
home_team = "Juventus"
away_team = "Inter"

# --- CÁLCULO DE GOLES ESPERADOS ---
lam_home = expected_goals_from_elo(elo_attack[home_team], elo_defense[away_team])
lam_away = expected_goals_from_elo(elo_attack[away_team], elo_defense[home_team])

print(f"Expected goals (Juventus): {lam_home:.2f}")
print(f"Expected goals (Inter): {lam_away:.2f}")

# --- PROBABILIDADES DE RESULTADO ---
probs = match_outcome_probabilities(lam_home, lam_away)
print("Probabilidades estimadas:")
for key, value in probs.items():
    print(f"{key}: {value:.2%}")
