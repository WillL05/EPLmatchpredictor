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
    def __str__(self):
        return(f"DataFrame shape: {self.df.shape[0]} x {self.df.shape[1]}")
