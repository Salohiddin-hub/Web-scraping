# 1. Read the largest_companies.csv file using Pandas and extract only the Country column.
# 2. Read the world_population.csv file and print the first 10 rows to the terminal using print().
# Read the CSV file into Pandas and store it in a variable named df.
# Print the first 7 rows of the DataFrame (use a specific argument instead of the default 5).
# Print the last 3 rows of the DataFrame.
# Print the shape of the DataFrame to see the total number of rows and columns.
# Print the info() summary to check the column names, non-null counts, and data types (Dtype).

import pandas as pd
df=pd.read_csv(r"C:\Users\zz560\Desktop\Web scraping job preparation\Pandas\countries of the world.csv", usecols=["Country"])
print(df)
dm=pd.read_csv(r"C:\Users\zz560\Desktop\Web scraping job preparation\Pandas\world_population.csv", nrows=10)
print(dm)
print(dm.head(7))
print(dm.tail(3))
print(dm.shape)
print(dm.info())