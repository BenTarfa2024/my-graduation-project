import pandas as pd
from sklearn.model_selection import train_test_split
from src.model import train_model

# تحميل البيانات
data = pd.read_csv("data/sample_data.csv")

X = data[["temperature", "population"]]
y = data["energy_demand"]

# تقسيم البيانات
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# تدريب النموذج
model = train_model(X_train, y_train)

print("تم تدريب النموذج وحفظه كـ model.pkl")
