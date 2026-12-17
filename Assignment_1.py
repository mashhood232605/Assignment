import pandas as pd
from colorama import Fore, init

FILE_NAME = "new.txt"
BLUE = Fore.BLUE
RED = Fore.RED
RESET = Fore.RESET
init(autoreset=True)

df = pd.read_csv(FILE_NAME)
df["Date"] = pd.to_datetime(df["Date"])
print("The Original Data is:\n", df)

try:
    year = int(input("Enter Year: "))
    month = int(input("Enter Month (1-12): "))
    if month < 1 or month > 12:
        raise ValueError("Month must be between 1 and 12.")
except ValueError as error:
    print("Invalid Input:", error)
    exit()

# 1. Yearly Report
year_data = df[df["Date"].dt.year == year]
if year_data.empty:
    print("No data available for this year.")
    exit()
highest = year_data.loc[year_data["Temperature"].idxmax()]
lowest = year_data.loc[year_data["Temperature"].idxmin()]
humid = year_data.loc[year_data["Humidity"].idxmax()]
print("\nYEARLY REPORT")
print("Highest:", highest["Temperature"], "C on", highest["Date"].strftime("%B %d"))
print("Lowest:", lowest["Temperature"], "C on", lowest["Date"].strftime("%B %d"))
print("Humid:", humid["Humidity"], "% on", humid["Date"].strftime("%B %d"))

# 2. Monthly Average
month_data = df[(df["Date"].dt.year == year) & (df["Date"].dt.month == month)]
print("\nMONTHLY AVERAGE")
if month_data.empty:
    print("No data available for this month.")
else:
    print("Average Temperature:", round(month_data["Temperature"].mean(), 2), "C")
    print("Average Humidity:", round(month_data["Humidity"].mean(), 2), "%")


# Common Temperature Chart Function
def temperature_chart(data):
    for index, row in data.iterrows():
        print(
            row["Date"].strftime("%d"),
            "+" * int(row["Temperature"]),
            row["Temperature"],
            "C",
        )


# 3. Temperature Chart
print("\nTEMPERATURE CHART")
temperature_chart(year_data)

# 4. BONUS CHART - Highest and Lowest Temperature
print("\nBONUS CHART")
if not month_data.empty:
    daily_data = month_data.groupby(month_data["Date"].dt.day)["Temperature"].agg(
        ["min", "max"]
    )
    print(pd.Timestamp(year, month, 1).strftime("%B %Y"))
    print()
    for day, row in daily_data.iterrows():
        lowest = int(row["min"])
        highest = int(row["max"])
        low_bar = BLUE + "+" * lowest + RESET
        high_bar = RED + "+" * highest + RESET
        print(f"{day:02d} " f"{low_bar} {lowest:02d}C - " f"{high_bar} {highest:02d}C")
