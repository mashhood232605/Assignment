import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
    root_mean_squared_error,
)
from sklearn.model_selection import train_test_split

df = pd.read_csv("house_price_dataset.csv")

X = df[["Area_sqft", "Bedrooms"]]
Y = df["Price_PKR"]

print(df.head())
print(df.shape)

NEW_HOUSE_AREA = 1600
NEW_HOUSE_BEDROOMS = 3

print("House Dataset:")
print(df)

X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, Y_train)
y_pred = model.predict(X_test)

mae = mean_absolute_error(Y_test, y_pred)
mse = mean_squared_error(Y_test, y_pred)
rmse = root_mean_squared_error(Y_test, y_pred)
r2 = r2_score(Y_test, y_pred)

print("\nActual Prices:")
print(Y_test.values)

print("\nPredicted Prices:")
print(y_pred.round(2))

print("\nModel Evaluation:")
print("MAE:", round(mae, 2))
print("MSE:", round(mse, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 4))

new_house = pd.DataFrame(
    {"Area_sqft": [NEW_HOUSE_AREA], "Bedrooms": [NEW_HOUSE_BEDROOMS]}
)
predicted_price = model.predict(new_house)

print("\nNew House Prediction:")
print(f"Area: {NEW_HOUSE_AREA} sq ft")
print(f"Bedrooms: {NEW_HOUSE_BEDROOMS}")
print("Predicted Price: PKR", round(predicted_price[0], 2))


plt.figure(figsize=(8, 5))
plt.scatter(df["Area_sqft"], df["Price_PKR"], alpha=0.5)
plt.xlabel("Area (Square Feet)")
plt.ylabel("House Price (PKR)")
plt.title("House Area vs House Price")
plt.show()

plt.figure(figsize=(8, 5))
plt.scatter(Y_test, Y_test, label="Actual Prices", marker="o", alpha=0.5)
plt.scatter(Y_test, y_pred, label="Predicted Prices", marker="x", alpha=0.7)
plt.xlabel("Actual House Prices (PKR)")
plt.ylabel("Predicted House Prices (PKR)")
plt.title("Actual vs Predicted House Prices")
plt.legend()
plt.show()

plt.figure(figsize=(10, 5))
plt.plot(Y_test.values[:50], label="Actual Prices", marker="o")
plt.plot(y_pred[:50], label="Predicted Prices", marker="x")
plt.xlabel("Test House Index")
plt.ylabel("House Price (PKR)")
plt.title("Actual vs Predicted Prices Comparison")
plt.legend()
plt.show()

plt.figure(figsize=(8, 5))
metrics = ["MAE", "MSE", "RMSE"]
values = [mae, mse, rmse]
plt.bar(metrics, values)
plt.title("Model Evaluation Metrics")
plt.ylabel("Error Values")
plt.show()

plt.figure(figsize=(8, 5))
plt.scatter(df["Bedrooms"], df["Price_PKR"], alpha=0.5)
plt.xlabel("Number of Bedrooms")
plt.ylabel("House Price (PKR)")
plt.title("Bedrooms vs House Price")
plt.show()
