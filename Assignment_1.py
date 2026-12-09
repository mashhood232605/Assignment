import pandas as pd
df = pd.read_csv("new.txt")

### Data to Data Format
df["Date"] = pd.to_datetime(df["Date"])
print("The Original Data is :\n",df)


### 1

year = 2025

year_data = df[df["Date"].dt.year == year]

highest = year_data.loc[year_data["Temperature"].idxmax()]
lowest = year_data.loc[year_data["Temperature"].idxmin()]
humid = year_data.loc[year_data["Humidity"].idxmax()]

print("\nYEARLY REPORT")

print("Highest:", highest["Temperature"], "C on", highest["Date"].strftime("%B %d"))
print("Lowest:", lowest["Temperature"], "C on", lowest["Date"].strftime("%B %d"))
print("Humid:", humid["Humidity"], "% on", humid["Date"].strftime("%B %d"))


### 2

month = 1

month_data = df[df["Date"].dt.month == month]

print("\nMONTHLY AVERAGE")

print("Average Temperature:", round(month_data["Temperature"].mean(), 2), "C")
print("Average Humidity:", round(month_data["Humidity"].mean(), 2), "%")


### 3

print("\nTEMPERATURE CHART")

for index, row in year_data.iterrows():

    print(row["Date"].strftime("%d"), "+" * row["Temperature"], row["Temperature"], "C")


### 4

print("\nBONUS CHART")

month_data = month_data.sort_values(
    by="Temperature",
    ascending=False
)

for index, row in month_data.iterrows():

    print(row["Date"].strftime("%d"), "+" * row["Temperature"], row["Temperature"], "C")
