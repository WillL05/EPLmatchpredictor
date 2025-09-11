import os
import requests
#from dotenv import load_dotenv
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_score
from bs4 import BeautifulSoup
import cloudscraper
import time

#load_dotenv()
#api_key = os.getenv('KEY')
def load_csv():
    csv = pd.read_csv("test2.csv",index_col=0)
    csv.columns = csv.columns.str.lower()
    
    csv["date"] = pd.to_datetime(csv["date"])
    csv["home/away"] = csv["venue"].astype("category").cat.codes
    csv["team_code"] = csv["team"].astype("category").cat.codes
    csv["venue_code"] = csv["venue"].astype("category").cat.codes
    csv["opponent_code"] = csv["opponent"].astype("category").cat.codes
    csv["hour"] = csv["time"].str.replace(":.+","",regex=True).astype(int)
    csv["day_code"] = csv["date"].dt.dayofweek
    csv["target"] = (csv["result"] == "W").astype("int")
    return csv

def web_scraping():
    url = "https://fbref.com/en/comps/9/2024-2025/2024-2025-Premier-League-Stats"
    scraper = cloudscraper.create_scraper()
    html = scraper.get(url)
    soup = BeautifulSoup(html.text)
    
    standings_table = soup.select('table.stats_table')[0]
    links = standings_table.find_all('a')
    links = [l.get("href") for l in links]
    
    links = [l for l in links if '/squads/' in l]
    team_name_list = []
    for i in range(0,len(links),1):
        team_name = links[i].split('/')[5]          
        team_name = team_name.replace("-Stats", "") 
        team_name = team_name.replace("-", " ")
        team_name_list.append(team_name)  

    team_urls = [f"https://fbref.com{l}" for l in links]
    for i in range(0,len(team_urls),1):
        team_url = team_urls[i]
        scraper = cloudscraper.create_scraper()
        data = scraper.get(team_url)
        time.sleep(10)
        matches = pd.read_html(data.text, match = "Scores & Fixtures")
        soup = BeautifulSoup(data.text)
        links = soup.find_all('a')
        links = [l.get("href") for l in links]
        links = [l for l in links if l and 'all_comps/shooting/' in l]
        scraper = cloudscraper.create_scraper()
        data = scraper.get(f"https://fbref.com{links[0]}")
               
        shooting = pd.read_html(data.text,match="Shooting", header=[1])[0]    
        index = shooting[(shooting['Comp'] != "Premier League")].index
        shooting = shooting.drop(index)
        shooting = shooting.drop(['Date','Time','Comp','Round','Day','Venue','Result','GF','GA','Opponent','Match Report'],axis=1)
        shooting = shooting.drop(['Gls','SoT%','G/Sh','G/SoT','xG','npxG', 'npxG/Sh', 'G-xG','np:G-xG'],axis=1)
        index = matches[0][((matches[0].Comp != "Premier League"))].index
        matches = matches[0].drop(index)
        matches = matches.reset_index(drop = True)
        shooting = shooting.reset_index(drop = True)
        matches_merged = pd.concat([matches,shooting], axis = 1)
        matches_merged['team'] = team_name_list[i]
        
        if(i < 1):
            matches_csv = matches_merged.to_csv()
        if(i >= 1):
            matches_csv = matches_merged.to_csv(header=False)

        with open("test2.csv","a") as outfile:
            outfile.write(matches_csv)



def rolling_averages(group,cols,new_cols):
    group = group.sort_values("date")
    rolling_stats = group[cols].rolling(3,closed='left',min_periods = 1 ).mean()#does not include current weeks data, only previous
    group[new_cols] = rolling_stats.fillna(0)
    group = group.dropna(subset=new_cols)
    return group

def make_predictions(data,predictors):
    random_forest = RandomForestClassifier(n_estimators=50, min_samples_split=10, random_state=1)
    train = data[data["date"] <= '2025-01-01']
    test = data[data["date"] >= "2023-01-01"]
    random_forest.fit(train[predictors], train["target"])
    preds = random_forest.predict(test[predictors])
    combined = pd.DataFrame(dict(actual = test["target"],prediction = preds))
    precision = precision_score(test["target"],preds)
    print(combined)
    return combined,precision

def main():
    cleaned_data = load_csv()
    grouped_matches = cleaned_data.groupby("team")
    group = grouped_matches.get_group("Manchester City")

    cols = ["gf","ga","sh","sot","dist","fk","pk","pkatt"]
    new_cols = [f"{c}_rolling" for c in cols]
    rolling_averages(group,cols,new_cols)
    matches_rolling = cleaned_data.groupby("team").apply(lambda x: rolling_averages(x,cols,new_cols))
    matches_rolling = matches_rolling.droplevel('team')
    matches_rolling.index = range(matches_rolling.shape[0])
    predictors = ["venue_code","opponent_code","hour","day_code","target"]
    combined,precision = make_predictions(matches_rolling,predictors+new_cols)
    combined = combined.merge(matches_rolling[["date","team","opponent","result","venue_code"]],left_index=True,right_index=True)
    class MissingDict(dict):
        __missing__ = lambda self, key: key
    maps_values = {
        "Brighton and Hove Albion": "Brighton",
        "Manchester United": "Manchester Utd",
        "Newcastle United": "Newcastle Utd",
        "Tottenham Hotspur": "Tottenham", 
        "West Ham United": "West Ham",
        "Wolverhampton Wanderers": "Wolves",
        "Nott'ham Forest":"Nottingham Forest",
        "Ipswich Town": "Ipswich" ,
        "Brighton": "Brighton",
    }
    mapping = MissingDict(**maps_values)
    combined["new_team"] = combined["team"].map(mapping)
    combined["new_opponent"] = combined["opponent"].map(mapping)

    merged = combined.merge(
        combined, 
        left_on=["date","new_team"], 
        right_on=["date","new_opponent"]
    )
    merged_csv = merged.to_csv()
    with open ("predictions.csv","w") as outfile:
        outfile.write(merged_csv)

def get_prediction(home,away):
    df = pd.read_csv('predictions.csv')
    
    match = df[(df['new_team_x'] == home) & (df['new_opponent_x'] == away)]
    print(match)
    match = match[match['venue_code_x'] == 1]
    print(match)
    prediction = match['prediction_x']
    prediction = prediction.to_string(index = False)
    if prediction == "0":
        return(home+ " will lose to " +away)
    elif prediction == "1": 
        return(home+ " will beat " +away)

#web_scraping()
main()
print(get_prediction("Manchester City","Tottenham"))