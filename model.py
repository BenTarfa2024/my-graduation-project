import joblib
from sklearn.linear_model import LinearRegression

def train_model(X, y):
    model = LinearRegression()
    model.fit(X, y)
    joblib.dump(model, "model.pkl")
    return model

def load_model():
    return joblib.load("model.pkl")
