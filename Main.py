import os
import requests
from dotenv import load_dotenv
import json

load_dotenv()
api_key = os.getenv('KEY')

def get_data():
    url = "https://v3.football.api-sports.io/teams/statistics"

    querystring = {
        "season": "2021",
        "team": "33",     
        "league": "39"    
    }

    headers = {
        "x-rapidapi-host": "v3.football.api-sports.io",
        "x-rapidapi-key": api_key
    }

    response = requests.get(url, headers=headers, params=querystring)

    
    if response.status_code == 200:
        data = response.json()
        
        print(json.dumps(data, indent=2))
    else:
        print(f"Error {response.status_code}: {response.text}")

get_data()
