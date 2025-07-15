import os
import requests
from dotenv import load_dotenv
import json
import pandas as pd

load_dotenv()
api_key = os.getenv('KEY')

def get_data():
    #url = "https://v3.football.api-sports.io/fixtures/headtohead?h2h=36-35"

    

    #headers = {
    #    "x-rapidapi-host": "v3.football.api-sports.io",
    #    "x-rapidapi-key": api_key
    #}

    #response = requests.get(url, headers=headers)
    with open('h2h.json','r') as file:
        data = json.load(file)
    
    list_of_dicts = [*data.items()]
    #print((list_of_dicts[5][1][0]))#individal games...last digit = game
    individual_game = list_of_dicts[5][1][0]
    #print(individual_game)
    #print(json.dumps(list_of_dicts[5][1][0], indent=2))
    individual_game_list = [*individual_game.items()]
    #print(individual_game_list)
    #print(individual_game_list[-1][1])#scores
    score_list = [*individual_game_list[-1][1].items()]
    #print(score_list)
    HT_score = [*score_list[0][1].items()]
    FT_score = [*score_list[1][1].items()]
    print(HT_score)
    print(FT_score)

    #if response.status_code == 200 :
    #    data = response.json()
        
    #    print(json.dumps(data, indent=2))
    #    for i in range(0,0,1):
    #        print("for loop",data[i])
            
    #else:
    #    print(f"Error {response.status_code}: {response.text}")

get_data()