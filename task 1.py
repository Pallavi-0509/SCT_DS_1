import pandas as pd
import matplotlib.pyplot as plt
file_path = "E:\\Not college\\IIIIII\\API_SP.POP.TOTL_DS2_en_csv_v2_130083.csv"
df = pd.read_csv(file_path, skiprows=4)
year = "2020"
population_data = df[["Country Name", year]].dropna()
top10 = population_data.sort_values(by=year, ascending=False).head(10)
plt.figure(figsize=(10, 6))
plt.bar(top10["Country Name"], top10[year], color='skyblue')
plt.xticks(rotation=45, ha='right')
plt.xlabel("Country")
plt.ylabel("Population (2020)")
plt.title("Top 10 Countries by Population in 2020")
plt.tight_layout()
plt.show()

