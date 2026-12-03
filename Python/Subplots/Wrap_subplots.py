import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# "Wrap" the column variable into the rows for many levels
sns.relplot(
    data=fmri.query("region == 'frontal'"), kind="line",
    x="timepoint", y="signal", hue="event", style="event",
    col="subject", col_wrap=5,
    height=3, aspect=.75, linewidth=2.5,)
