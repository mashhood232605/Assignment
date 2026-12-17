import pandas as pd
from colorama import Fore, init

init(autoreset=True)
class WeatherReport:
    def __init__(self):
        self.file_name = "new.txt"
        self.BLUE = Fore.BLUE
        self.RED = Fore.RED
        self.RESET = Fore.RESET
        self.df = pd.read_csv(self.file_name)
        self.df["Date"] = pd.to_datetime(self.df["Date"])
        
    # Get Year and Month
    def get_input(self):
        try:
            year = int(input("Enter Year: "))
            month = int(input("Enter Month (1-12): "))
            if month < 1 or month > 12:
                raise ValueError("Month must be between 1 and 12.")
            return year, month
        except ValueError as error:
            print("Invalid Input:", error)
            return None, None

    # 1. Yearly Report
    def yearly_report(self, year):
        year_data = self.df[self.df["Date"].dt.year == year]
        if year_data.empty:
            print("No data available for this year.")
            return None
        highest = year_data.loc[year_data["Temperature"].idxmax()]
        lowest = year_data.loc[year_data["Temperature"].idxmin()]
        humid = year_data.loc[year_data["Humidity"].idxmax()]
        print("\nYEARLY REPORT")
        print(
            "Highest:", highest["Temperature"], "C on",
            highest["Date"].strftime("%B %d")
        )
        print(
            "Lowest:", lowest["Temperature"], "C on",
            lowest["Date"].strftime("%B %d")
        )
        print(
            "Humid:", humid["Humidity"], "% on",
            humid["Date"].strftime("%B %d")
        )
        return year_data

    # 2. Monthly Average
    def monthly_average(self, year, month):
        month_data = self.df[
            (self.df["Date"].dt.year == year) &
            (self.df["Date"].dt.month == month)
        ]
        print("\nMONTHLY AVERAGE")
        if month_data.empty:
            print("No data available for this month.")
        else:
            print(
                "Average Temperature:",
                round(month_data["Temperature"].mean(), 2), "C"
            )
            print(
                "Average Humidity:",
                round(month_data["Humidity"].mean(), 2), "%"
            )
        return month_data

    # Common Temperature Chart
    def temperature_chart(self, data):
        for index, row in data.iterrows():
            print(
                row["Date"].strftime("%d"),
                "+" * int(row["Temperature"]),
                row["Temperature"],
                "C"
            )

    # 3. Temperature Chart
    def show_temperature_chart(self, year_data):
        print("\nTEMPERATURE CHART")
        self.temperature_chart(year_data)

    # 4. Bonus Chart
    def bonus_chart(self, month_data, year, month):
        print("\nBONUS CHART")
        if not month_data.empty:
            daily_data = month_data.groupby(
                month_data["Date"].dt.day
            )["Temperature"].agg(["min", "max"])
            print(pd.Timestamp(year, month, 1).strftime("%B %Y"))
            print()
            for day, row in daily_data.iterrows():
                lowest = int(row["min"])
                highest = int(row["max"])
                low_bar = self.BLUE + "+" * lowest + self.RESET
                high_bar = self.RED + "+" * highest + self.RESET
                print(
                    f"{day:02d} "
                    f"{low_bar} {lowest:02d}C - "
                    f"{high_bar} {highest:02d}C"
                )

    # Main Function
    def run(self):
        print("The Original Data is:\n", self.df)
        year, month = self.get_input()
        if year is None:
            return
        year_data = self.yearly_report(year)
        if year_data is None:
            return
        month_data = self.monthly_average(year, month)
        self.show_temperature_chart(year_data)
        self.bonus_chart(month_data, year, month)

# Create Object
weather = WeatherReport()

# Call Main Function
weather.run()
