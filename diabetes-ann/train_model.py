import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

print("Memuat dataset...")

df = pd.read_csv("diabetes.csv")

X = df.drop("Outcome", axis=1)
y = df["Outcome"]

# normalisasi
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# split data
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled,
    y,
    test_size=0.2,
    random_state=42
)

print("Melatih model ANN...")

model = MLPClassifier(
    hidden_layer_sizes=(16, 8),
    activation="relu",
    solver="adam",
    max_iter=1000,
    random_state=42
)

model.fit(X_train, y_train)

# evaluasi
pred = model.predict(X_test)
acc = accuracy_score(y_test, pred)

print(f"Akurasi Model: {acc*100:.2f}%")

# simpan model
joblib.dump(model, "model.pkl")
joblib.dump(scaler, "scaler.pkl")

print("Model berhasil disimpan.")