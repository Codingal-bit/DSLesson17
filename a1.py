import pandas as pd
import numpy as np
import seaborn as sb
import matplotlib.pyplot as plt

HouseDF = pd.read_csv("Data Science/Lesson 17/USA_Housing.csv")

print(HouseDF.head())

print(HouseDF.info())

print(HouseDF.columns)

sb.pairplot(HouseDF)
plt.show()

sb.heatmap(HouseDF.corr(), annot=True)
plt.show()