import pandas as pd

class Data:

    def __init__(self, file):
        self.file = file
        
    def prep(self):
        self.df = pd.read_csv(self.file)
        rem_cols = ["comp", "match report", "notes", "attendance", "season"]
        self.df = self.df.drop(columns=rem_cols)
        self.df["date"] = pd.to_datetime(self.df["date"])
        self.df.sort_values(by="date")

    def get_head(self):
        return self.df.head()
    
    def get_tail(self):
        return self.df.tail()

    def get_df(self):
        return self.df
    
    def get_teams(self):
        self.team_list = self.df["team"].unique()
        self.teams_dict = {}
        for team in self.team_list:
            self.teams_dict[f"{team}"] = self.df[self.df["team"].isin([f"{team}"])].sort_values(by="date")
        return self.teams_dict

    def __str__(self):
        return(f"DataFrame shape: {self.df.shape[0]} x {self.df.shape[1]}")
