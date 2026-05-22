import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import (
    train_test_split,
    cross_val_score
)

from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LinearRegression

from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    mean_absolute_error,
    r2_score
)

# ==============================
# LOAD DATASET
# ==============================

df = pd.read_csv("../dataset/housing.csv")

# ==============================
# FEATURE SELECTION
# ==============================

features = [
    "bedrooms",
    "bathrooms",
    "sqft_living",
    "floors",
    "waterfront",
    "condition"
]

X = df[features]
y = df["price"]

# ==============================
# OUTLIER REMOVAL
# ==============================

Q1 = y.quantile(0.25)
Q3 = y.quantile(0.75)

IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

mask = (y >= lower_bound) & (y <= upper_bound)

X = X[mask]
y = y[mask]

# ==============================
# TRAIN TEST SPLIT
# ==============================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ==============================
# NORMALIZATION
# ==============================

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ==============================
# MODEL TRAINING
# ==============================

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train_scaled, y_train)

# ==============================
# PREDICTIONS
# ==============================

predictions = model.predict(X_test_scaled)

# ==============================
# EVALUATION
# ==============================

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("Mean Absolute Error:", mae)
print("R2 Score:", r2)

# ==============================
# CROSS VALIDATION
# ==============================

cv_scores = cross_val_score(
    model,
    X_train_scaled,
    y_train,
    cv=5,
    scoring="r2"
)

print("Cross Validation Scores:", cv_scores)
print("Average CV Score:", np.mean(cv_scores))

# ==============================
# SAVE MODEL + SCALER
# ==============================

joblib.dump(model, "../model/house_model.pkl")
joblib.dump(scaler, "../model/scaler.pkl")

print("Model and scaler saved successfully.")