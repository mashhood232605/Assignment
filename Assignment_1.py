import pandas as pd
df = pd.read_csv("new.txt")

# Convert Date to datetime format
df["Date"] = pd.to_datetime(df["Date"])
print("The Original Data is:\n", df)

# User Input
YEAR = int(input("Enter Year: "))
MONTH = int(input("Enter Month (1-12): "))

# 1. Yearly Report
year_data = df[df["Date"].dt.year == YEAR]
highest = year_data.loc[year_data["Temperature"].idxmax()]
lowest = year_data.loc[year_data["Temperature"].idxmin()]
humid = year_data.loc[year_data["Humidity"].idxmax()]
print("\nYEARLY REPORT")

print("Highest:", highest["Temperature"], "C on", highest["Date"].strftime("%B %d"))
print("Lowest:", lowest["Temperature"], "C on", lowest["Date"].strftime("%B %d"))
print("Humid:", humid["Humidity"], "% on", humid["Date"].strftime("%B %d"))

# 2. Monthly Average
month_data = df[
    (df["Date"].dt.year == YEAR) &
    (df["Date"].dt.month == MONTH)
]
print("\nMONTHLY AVERAGE")

print("Average Temperature:", round(month_data["Temperature"].mean(), 2), "C")
print("Average Humidity:", round(month_data["Humidity"].mean(), 2), "%")

# 3. Temperature Chart
print("\nTEMPERATURE CHART")

for index, row in year_data.iterrows():
    print(row["Date"].strftime("%d"), "+" * row["Temperature"], row["Temperature"], "C")

# 4. Bonus Chart
print("\nBONUS CHART")

month_data = month_data.sort_values(
    by="Temperature",
    ascending=False
)
for index, row in month_data.iterrows():
    print(row["Date"].strftime("%d"), "+" * row["Temperature"], row["Temperature"], "C")
