import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("electricity_data.csv")
df["Timestamp"] = pd.to_datetime(df["Timestamp"])

# Sort
df = df.sort_values(by=["Sensor_ID", "Timestamp"])

# Time difference (hours)
df["time_hr"] = df.groupby("Sensor_ID")["Timestamp"].diff().dt.total_seconds() / 3600
df["time_hr"] = df["time_hr"].fillna(0.25)  # 15 minutes

# Energy calculation
df["Energy_kWh"] = df["Power (kW)"] * df["time_hr"]

# Remove anomalies
df = df[df["Anomaly_Label"] == 0]

# Features & target
features = [
    "Voltage (V)",
    "Current (A)",
    "Power (kW)",
    "Power_Factor",
    "Frequency (Hz)"
]

X = df[features]
y = df["Energy_kWh"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "model.pkl")

print("✅ Model trained & saved as model.pkl")
