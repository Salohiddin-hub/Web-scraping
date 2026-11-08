import pandas as pd
dm=pd.read_csv(r"C:\Users\zz560\Desktop\Web scraping job preparation\Pandas\world_population.csv")

# specific_countries=['Bangladesh', 'Brazil']
# print(dm[dm['Country'].isin(specific_countries)])
# print(dm[dm["Rank"]<=10])
# print(dm[dm['Country'].str.contains('United')])

dm2=dm.set_index("Country")
print(dm2)