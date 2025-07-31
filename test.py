import pandas as pd

url = "https://fbref.com/en/comps/9/schedule/Premier-League-Scores-and-Fixtures"
tables = pd.read_html(url)
fixtures = tables[0]
print(fixtures.head())