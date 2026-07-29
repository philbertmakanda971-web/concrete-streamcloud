import pandas as pd
import pickle
from sklearn.preprocessing import StandardScaler

# Load the dataset
df = pd.read_excel("Concrete_Data.xls")

# Select the input features (exclude the target column)
X = df.iloc[:, :-1]

# Create and fit the scaler
scaler = StandardScaler()
scaler.fit(X)

# Save the scaler
with open("scaler.pkl", "wb") as f:
    pickle.dump(scaler, f)

print("✅ scaler.pkl has been created successfully!")