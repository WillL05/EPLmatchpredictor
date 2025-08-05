from matplotlib import axes
from data import *
import matplotlib.pyplot as plt
from bokeh.io import output_file, show
from bokeh.layouts import gridplot
from bokeh.plotting import figure

file = "matches.csv"

df = Data(file)
df.prep()
man_city = df.get_teams()["Manchester City"]

output_file("result_variables.html")

X = man_city["result"]
rem_cols = ["result", "time", "captain"]
y = man_city.drop(rem_cols, axis=1)
y_columns = y.columns

plot_dict = {}
for col in y_columns:
    plot_dict[f"Result-{col}"] = figure(background_fill_color="#1f1f1f")
    plot_dict[f"Result-{col}"].scatter(X, y[col], size=5, color="#00ffc3")

print(list(plot_dict.values()))
grid = gridplot(list(plot_dict.values()), ncols = 5)
show(grid)
# fig, ax = plt.subplots(5, 4)
# index = 0
# for i in range(5):
#     for j in range(4):
#         ax[j, i].scatter(X, y[y.columns[index]])
#         ax[j, i].set_title(f"Result - {y.columns[index]}")
#         i+=1

plt.show()