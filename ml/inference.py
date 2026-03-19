import joblib

model = joblib.load("ml/models/delay_model.pkl")

def predict_delay(event):
    features = [[
        event["distance"],
        event["traffic"],
        event["weather"]
    ]]
    
    prediction = model.predict(features)[0]
    event["predicted_delay"] = float(prediction)
    
    return event