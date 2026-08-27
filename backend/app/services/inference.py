import joblib
import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL_PATH = os.path.join(BASE_DIR, "models", "house_price.pkl")

model = None

def load_model():
    global model
    model = joblib.load(MODEL_PATH)

def predict_price(df):
    return float(model.predict(df)[0])