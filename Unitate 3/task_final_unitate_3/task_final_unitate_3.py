

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv('Task3.csv')
# sns.histplot(x=df['quantity_sold'], bins=200,kde=True,color='green',edgecolor='black')
# plt.title("Distribution of Sold Product")
# plt.xlabel("Quantity Sold")
# plt.ylabel("Number of products")
# plt.grid(True, linestyle="--", alpha=0.5)
# plt.tight_layout()
# plt.show()

# sns.boxplot(data=df,x=df['quantity_sold'],legend=True,palette='pastel')
# plt.title('Density of sold products')
# plt.xlabel('Product sold')
# plt.grid(True)
# plt.tight_layout()
# plt.show()

# sns.boxplot(data=df,x=df['quantity_sold'],y=df['category'],legend=True,palette='pastel')
# plt.title('Quantity sold for each category')
# plt.xlabel('Product sold')
# plt.ylabel('Category')
# plt.grid(True)
# plt.tight_layout()
# plt.show()

# numerical_df=df.select_dtypes(include='number')
# matrix=numerical_df.corr()
#########################################################################
# annot = True pune valori care vor putea fii comparate ulterior(foarte folositor)
# #cmap='coolwarm' ne va face sa arate ca un heat map cu cat valoarea e mai aproape va fii mai aprinsa spre rosu culoare(foarte folositor)
############################################################################
# sns.heatmap(data=matrix, fmt=".2f",annot=True,cmap='coolwarm')
# plt.title("Correlation Matrix Between The Numerical Columns ")
# plt.show()


# features=['num_of_ratings','rating','price']

# fig, axs = plt.subplots(1, 3, figsize=(14, 7))

# def plot_scatter_with_trend(ax, x, y="quantity_sold"):
#     sns.regplot(data=df, x=x, y=y, ax=ax, line_kws={"color": "green"}, lowess=True)
#     ax.set_title(f"{x} vs {y}")
#     ax.set_xlabel(x)
#     ax.set_ylabel(y)
#     ax.grid(True, linestyle="--", alpha=0.3)

# for i, feature in enumerate(features):
#     plot_scatter_with_trend(axs[i], feature)

# plt.tight_layout()
# plt.show()
print(df.columns)