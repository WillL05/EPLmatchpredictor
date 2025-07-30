import os
import requests
from dotenv import load_dotenv
import json
import pandas as pd

load_dotenv()
api_key = os.getenv('KEY')

all_data = []
dicts = {
    "home_team":"",
    "away_team":"",
    "HT_score":"",
    "FT_score":""
}

def get_h2h_data():
    #url = "https://v3.football.api-sports.io/fixtures/headtohead?h2h={home_team_id}-{away_team_id}"
    #headers = {
    #    "x-rapidapi-host": "v3.football.api-sports.io",
    #    "x-rapidapi-key": api_key
    #}
    #response = requests.get(url, headers=headers)
    #if response.status_code == 200 :
    #    data = response.json()
    #    print(json.dumps(data, indent=2))
    #    for i in range(0,0,1):
    #        print("for loop",data[i])    
    #else:
    #    print(f"Error {response.status_code}: {response.text}")

    with open('h2h.json','r') as file:
        data = json.load(file)
    
    list_of_dicts = [*data.items()]
    #print((list_of_dicts[5][1][0]))#individal games...last digit = game
    for i in range(0,len(list_of_dicts),1):
        individual_game = list_of_dicts[5][1][i]
        individual_game_list = [*individual_game.items()]
        score_list = [*individual_game_list[-1][1].items()]
        HT_score = [*score_list[0][1].items()]
        FT_score = [*score_list[1][1].items()]
        #print(HT_score)
        #print(FT_score)
        teams = individual_game_list[2][1]
        teams_list = [*teams.items()]
        home_team = teams_list[0]
        home_team_data = [*home_team[1].items()]

        if(home_team_data[3][1] == None):
            pass
        else:
            away_team = teams_list[1]
            dicts.update({"home_team":home_team})
            dicts.update({"away_team":away_team})
            dicts.update({"HT_score":HT_score})
            dicts.update({"FT_score":FT_score})
            #print(dicts)
            all_data.append(dicts.copy())     
                  
def percentage_win():
    win_count = 0
    for x in range(0,len(all_data),1):
        home_team = all_data[x]["home_team"]
        hm_tm_list = [*home_team[1].items()]
        win_bool = hm_tm_list[3] 
        if(win_bool[1] == True):
            win_count += 1
        else:
            pass
    win_percent = win_count / len(all_data)
    win_percent = win_percent * 100
    return win_percent

def home_team_data(home_team_id):
    form_list = []
    season = 2021
    while(season < 2024):
        #url = f"https://v3.football.api-sports.io/teams/statistics?league=39&season={season}&team={home_team_id}"
        headers = {
            "x-rapidapi-host": "v3.football.api-sports.io",
            "x-rapidapi-key": api_key
        }
        response = requests.get(url, headers=headers)
        if response.status_code == 200 :
            print("response success")
            home_team_data = response.json()
            
        else:
            print(f"Error {response.status_code}: {response.text}")
        

        home_team_data = [*home_team_data.items()]
        #print(type(home_team_data[5][1]))
        home_team_data = [*home_team_data[5][1].items()]
        #print(home_team_data[2])
        form = home_team_data[2][1]
        if(form != None):
            form_list.append(form)
        season+=1
    return form_list

def load_csv(redundant_teams):
    csv = pd.read_csv("matches.csv",index_col=0)
    #print(csv.head().to_string())
    #print(csv["team"])

    csv = csv[~csv['team'].isin(redundant_teams)]
    print(csv["team"].value_counts())

    #for i in redundant_teams:
        
    #    redun_teams = csv.loc[csv['team'] == i]
    #    print(redun_teams)
    #    if(str(redun_teams) != "Empty DataFrame"):
    #        csv.drop([i],inplace=True)
    #    else:
    #        continue
    #print(csv["team"].value_counts())

#get_h2h_data()
#win_percent = percentage_win()
#print(win_percent,"%")
#form = home_team_data(35)
#print(form)
redundant_teams = ["Leeds United","Burnley","West Bromwich Albion","Norwich City", "Watford"]
load_csv(redundant_teams)