import os
import requests

def get_data():
    api_key = os.getenv('KEY')
    
    url = "https://v3.football.api-sports.io/teams?id=33"
    headers = {
        "x-rapidapi-host": "v3.football.api-sports.io",
        "x-rapidapi-key": api_key
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f"Error: {response.status_code} - {response.text}")
        return

    data = response.json()
    print(data)

get_data()
