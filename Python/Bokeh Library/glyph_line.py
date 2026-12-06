# --- 1. Prepare Data ---
x_vals = [1, 2, 3, 4, 5]
y_vals = [2, 5, 8, 2, 7]

# --- 2. Create a figure ---
p = figure(title="Adding Multiple Glyphs")

# --- 3. Add Glyphs ---
# Add a line glyph first
p.line(x_vals, y_vals, line_width=2, legend_label="Line")

# ==> UNCOMMENT the line below to add circle markers on top of the line.
p.circle(x_vals, y_vals, size=10, color="red", legend_label="Circles")

# ==> UNCOMMENT the line below to add square markers with transparency.
p.square(x_vals, [1, 4, 7, 1, 6], size=12, color="navy", alpha=0.5, legend_label="Squares")

# --- 4. Customize and Show ---
# ==> UNCOMMENT the line below to make the legend clickable.
p.legend.click_policy="hide"

show(p)
