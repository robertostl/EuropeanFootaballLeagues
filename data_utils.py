
import pandas as pd
import numpy as np
import os
import requests

def mount_drive():
    from google.colab import drive
    drive.mount('/content/drive', force_remount=True)

def download_football_data(league_code: str, file_number: str, save_root: str = '/content/drive/My Drive'):
    csv_url = f"https://www.football-data.co.uk/mmz4281/24{file_number}/{league_code}.csv"
    save_path = os.path.join(save_root, league_code, f"{league_code}{file_number}.csv")

    os.makedirs(os.path.dirname(save_path), exist_ok=True)

    response = requests.get(csv_url)
    if response.status_code == 200:
        with open(save_path, "wb") as file:
            file.write(response.content)
        print(f"File downloaded successfully and saved to {save_path}")
        return save_path
    else:
        raise Exception(f"Failed to download file. Status code: {response.status_code}")

def load_match_data(file_path: str) -> pd.DataFrame:
    df = pd.read_csv(file_path)
    print("Loaded data with shape:", df.shape)
    print(df.info())
    return df

def get_unique_teams(df: pd.DataFrame):
    home_teams = df["HomeTeam"].unique()
    away_teams = df["AwayTeam"].unique()
    all_teams = sorted(set(home_teams) | set(away_teams))
    return all_teams

def create_new_matches(match_list: list[tuple]) -> pd.DataFrame:
    return pd.DataFrame([{"HomeTeam": home, "AwayTeam": away} for home, away in match_list])

def merge_with_new_matches(existing_df: pd.DataFrame, new_matches_df: pd.DataFrame) -> pd.DataFrame:
    return pd.concat([existing_df, new_matches_df], ignore_index=True)

def calculate_team_stats(df: pd.DataFrame, team: str, jornada: int, N: int):
    team_games = df.iloc[:jornada * N]
    home_games = team_games[team_games["HomeTeam"] == team]
    away_games = team_games[team_games["AwayTeam"] == team]

    GF = home_games["FTHG"].sum() + away_games["FTAG"].sum()
    GC = home_games["FTAG"].sum() + away_games["FTHG"].sum()
    GFL = home_games["FTHG"].sum()
    GCL = home_games["FTAG"].sum()
    GFV = away_games["FTAG"].sum()
    GCV = away_games["FTHG"].sum()
    P = len(home_games) + len(away_games)
    PL = len(home_games)
    PV = len(away_games)

    return GF, GFL, GFV, GC, GCL, GCV, P, PL, PV
