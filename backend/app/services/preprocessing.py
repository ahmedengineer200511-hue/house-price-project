import pandas as pd
from app.schemas.prediction import PredictionRequest

def prepare_data(data: PredictionRequest):
     
    df = pd.DataFrame([{
        "carpet_area_sqft": data.carpet_area_sqft,
        "floor_num": data.floor_num,
        "bathroom": data.bathroom,
        "balcony": data.balcony,
        "location_grouped": data.location,
        "Furnishing": data.furnishing,
        "Transaction": data.transaction,
        "Ownership": data.ownership,
        "facing": data.facing
    }])
    return df