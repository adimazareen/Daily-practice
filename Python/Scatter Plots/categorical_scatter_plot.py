import seaborn as sns
import matplotlib.pyplot as plt

# Load the "tips" dataset
tips = sns.load_dataset("tips")

# A stripplot adds random jitter to prevent points from overlapping completely
sns.catplot(data=tips, x="day", y="total_bill")
