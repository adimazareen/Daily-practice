from bokeh.plotting import figure, show

#  adjust some of the additional parameters to see what they do
plot = figure(
    height=300,
    width=300,
    title='Basic Line Plot',
    x_axis_label='x',
    y_axis_label='y'
)

#  replace some of the values with different numbers to see how the plot changes
x = [1, 2, 3, 4, 5]
y = [6, 7, 2, 1, 5]

# adjust some of the additional parameters to see what they do
plot.line(
    x,
    y,
    legend_label="Temperature",
    line_width=2,
    line_color="red",
)

show(plot)
