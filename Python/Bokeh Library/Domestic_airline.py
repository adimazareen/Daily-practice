from bokeh.plotting import figure, show

# set up the plot
plot = figure(
    height=300,
    width=600,
    title="Domestic Airline Passengers (2021)",
)

# use data from the monthly_values_df DataFrame
x = monthly_values_df.index  # x-axis is the number of the month
y = monthly_values_df["passengers"]  # y-axis is the number of passengers

# add a line glyph to the plot
plot.line(
    x,
    y,
    legend_label="Passengers",
    line_width=3,
    line_color="blue",
)

show(plot)
