from bokeh.plotting import figure, show

plot = figure(height=300, width=300)
x = [1, 2, 3, 4, 5]
y = [6, 7, 2, 1, 5]

# add a line chart to the plot
plot.line(x, y)

# add scatter markers to the plot
plot.scatter(x, y, size=15, color="red", alpha=0.5, marker="circle_dot")

show(plot)
