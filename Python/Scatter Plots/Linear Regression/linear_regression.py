import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
%pip install statsmodels

# Load the "tips" dataset
tips = sns.load_dataset("tips")

# Use regplot() to draw a scatterplot with a regression line
sns.regplot(x="total_bill", y="tip", data=tips);
