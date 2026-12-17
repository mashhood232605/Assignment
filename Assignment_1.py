import pandas as pd
from colorama import Fore, init


# ==================== CONSTANTS ====================

FILE_NAME = "new.txt"

DATE_COLUMN = "Date"
TEMPERATURE_COLUMN = "Temperature"
HUMIDITY_COLUMN = "Humidity"

MIN_MONTH = 1
MAX_MONTH = 12

init(autoreset=True)


# ==================== INPUT HANDLING ====================


def get_integer_input(message):
    """Get a valid integer input from the user."""
    try:
        value = input(message).strip()

        if not value:
            raise ValueError("Input cannot be empty.")

        return int(value)

    except ValueError:
        raise ValueError("Please enter a valid integer only.")


# ==================== TEMPERATURE CHART ====================


def temperature_chart(data):
    """Display daily temperature chart."""
    for _, row in data.iterrows():
        temperature = int(row[TEMPERATURE_COLUMN])

        print(
            row[DATE_COLUMN].strftime("%d"),
            "+" * temperature,
            row[TEMPERATURE_COLUMN],
            "C",
        )


# ==================== MAIN PROGRAM ====================


def main():
    try:
        # Read dataset
        df = pd.read_csv(FILE_NAME)

        # Validate required columns
        required_columns = [DATE_COLUMN, TEMPERATURE_COLUMN, HUMIDITY_COLUMN]

        for column in required_columns:
            if column not in df.columns:
                raise KeyError(f"Missing required column: {column}")

        # Convert date column
        df[DATE_COLUMN] = pd.to_datetime(df[DATE_COLUMN], errors="raise")

        print("ORIGINAL DATA")
        print(df)

        # Get user input
        year = get_integer_input("Enter Year: ")
        month = get_integer_input("Enter Month (1-12): ")

        if not MIN_MONTH <= month <= MAX_MONTH:
            raise ValueError("Month must be between 1 and 12.")

        # ================= YEARLY REPORT =================

        year_data = df[df[DATE_COLUMN].dt.year == year]

        if year_data.empty:
            raise ValueError("No data available for this year.")

        highest = year_data.loc[year_data[TEMPERATURE_COLUMN].idxmax()]

        lowest = year_data.loc[year_data[TEMPERATURE_COLUMN].idxmin()]

        highest_humidity = year_data.loc[year_data[HUMIDITY_COLUMN].idxmax()]

        print("\nYEARLY REPORT")

        print(
            "Highest Temperature:",
            highest[TEMPERATURE_COLUMN],
            "C on",
            highest[DATE_COLUMN].strftime("%B %d"),
        )

        print(
            "Lowest Temperature:",
            lowest[TEMPERATURE_COLUMN],
            "C on",
            lowest[DATE_COLUMN].strftime("%B %d"),
        )

        print(
            "Highest Humidity:",
            highest_humidity[HUMIDITY_COLUMN],
            "% on",
            highest_humidity[DATE_COLUMN].strftime("%B %d"),
        )

        # ================= MONTHLY AVERAGE =================

        month_data = df[
            (df[DATE_COLUMN].dt.year == year) & (df[DATE_COLUMN].dt.month == month)
        ]

        if month_data.empty:
            raise ValueError("No data available for this month.")

        average_temperature = month_data[TEMPERATURE_COLUMN].mean()

        average_humidity = month_data[HUMIDITY_COLUMN].mean()

        print("\nMONTHLY AVERAGE")

        print("Average Temperature:", round(average_temperature, 2), "C")

        print("Average Humidity:", round(average_humidity, 2), "%")

        # ================= TEMPERATURE CHART =================

        print("\nTEMPERATURE CHART")
        temperature_chart(year_data)

        # ================= BONUS CHART =================

        print("\nBONUS CHART")

        daily_data = month_data.groupby(month_data[DATE_COLUMN].dt.day)[
            TEMPERATURE_COLUMN
        ].agg(["min", "max"])

        for day, row in daily_data.iterrows():
            lowest_temperature = int(row["min"])
            highest_temperature = int(row["max"])

            print(
                f"{day:02d} "
                f"{Fore.BLUE}{'+' * lowest_temperature} "
                f"{lowest_temperature:02d}C"
                f" - "
                f"{Fore.RED}{'+' * highest_temperature} "
                f"{highest_temperature:02d}C"
            )

    except FileNotFoundError:
        print("Error: Dataset file not found.")

    except pd.errors.EmptyDataError:
        print("Error: Dataset file is empty.")

    except (ValueError, KeyError) as error:
        print(f"Error: {error}")

    except Exception as error:
        print(f"Unexpected Error: {error}")


# ==================== PROGRAM ENTRY POINT ====================

if __name__ == "__main__":
    main()
