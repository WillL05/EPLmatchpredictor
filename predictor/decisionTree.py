from data import *
import matplotlib.pyplot as plt

file = "matches.csv"

dt = Data(file)
dt.prep()
df = dt.get_df()

print(df[1000:1020])