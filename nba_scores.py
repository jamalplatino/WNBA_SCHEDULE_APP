import requests
from datetime import date
from var_dump import var_dump

language_code = "en"
today = date.today()
BASE_URL = "https://api.sportradar.com"
SCHEDULE_LINK = f"/wnba/trial/v8/{language_code}/games/{today.year}/{today.month}/{today.day}/schedule.json"
TEAM_LINK = f"/wnba/trial/v8/en/seasons/{today.year}/REG/teams/6f017f37-be96-4bdc-b6d3-0a0429c72e89/statistics.json"

headers = {
    "accept": "application/json",
    "x-api-key": "LgEp1CXkF52Kj2mwM5dYqs8QLFGUDzasj61CK7UV",
    }

def get_links():
    data = requests.get(BASE_URL + SCHEDULE_LINK, headers=headers)
    return data.json()

def get_schedules():
    schedules = get_links()
    games = schedules['games']

    for game in games:
        home_team = game['home']['name']
        away_team = game['away']['name']
        venue = game['venue']['name']
        clock = game['scheduled']
        address = game['venue']['address']

        print(f"--{schedules['league']['name']}---{schedules['date']}--")
        print("------------------------------")
        print(f"{home_team} vs {away_team}")
        print("------------------------------")
        print(f"{game['home']['alias']} vs {game['away']['alias']}")
        print("------------------------------")
        print(f"---{venue}---")
        print("------------------------------")
        print(f"{clock} --- {address}")
        print("      ")

get_schedules()

def get_stats():
    teams = requests.get(
        BASE_URL + TEAM_LINK, headers=headers).json()
    
    # var_dump(teams)

    # teams = list(filter(lambda x: x['name'] != "Team", teams))
    # teams.sort(key=lambda x: int(x['ppg']['rank']))

    # for i, team in enumerate(teams):
    #     name = team['name']
    #     nickname = team['nickname']
    #     ppg = team['ppg']['avg']
    #     print(f"{i + 1}. {name} - {nickname} - {ppg}")


# get_stats()