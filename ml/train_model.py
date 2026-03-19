import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

# Dummy training data
data = {
    "distance": [2,5,10,15,20],
    "traffic": [1,2,3,4,5],
    "weather": [1,2,1,3,2],
    "delay": [5,10,15,25,35]
}

df = pd.DataFrame(data)

X = df[["distance","traffic","weather"]]
y = df["delay"]

model = RandomForestRegressor()
model.fit(X, y)

joblib.dump(model, "ml/models/delay_model.pkl")

print("Model trained!")