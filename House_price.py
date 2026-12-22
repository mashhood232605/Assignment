from logging import root

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    root_mean_squared_error,
    r2_score
)

NEW_HOUSE_AREA = 1600
NEW_HOUSE_BEDROOMS = 3

# Dataset
Data = {
    "Area": [1000, 1200, 1500, 1800, 2000,
             2200, 2500, 2800, 3000, 3200],
    "Bedrooms": [2, 2, 3, 3, 4, 4, 4, 5, 5, 5],
    "Price": [5000000, 5500000, 7000000, 8500000,
              9500000, 10500000, 11500000,
              13500000, 14500000, 15500000]
}

df = pd.DataFrame(Data)
print("House Dataset:")
print(df)

X = df[["Area", "Bedrooms"]]
Y = df["Price"]

X_train, X_test, Y_train, Y_test = train_test_split(
    X,
    Y,
    test_size=0.2,
    random_state=42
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

new_house = pd.DataFrame({
    "Area": [NEW_HOUSE_AREA],
    "Bedrooms": [NEW_HOUSE_BEDROOMS]
})
predicted_price = model.predict(new_house)

print("\nNew House Prediction:")
print(f"Area: {NEW_HOUSE_AREA} sq ft")
print(f"Bedrooms: {NEW_HOUSE_BEDROOMS}")
print("Predicted Price: PKR", round(predicted_price[0], 2))
