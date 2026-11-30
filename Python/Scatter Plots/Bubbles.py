import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# Customizing the range of sizes
sns.relplot(
    data=tips, x="total_bill", y="tip",
    size="size", sizes=(15, 200))
