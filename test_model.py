from src.model import train_model
import pandas as pd

def test_train_model():
    data = pd.DataFrame({
        "temperature": [20, 25, 30],
        "population": [1000, 2000, 3000],
        "energy_demand": [150, 250, 400]
    })
    X = data[["temperature", "population"]]
    y = data["energy_demand"]
    model = train_model(X, y)
    assert model is not None
