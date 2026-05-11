from flask import Flask, render_template, request, jsonify
import numpy as np
import joblib

app = Flask(__name__)

# load model
model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")


def kategori_risiko(nilai):
    if nilai <= 30:
        return "Risiko Rendah", "low"
    elif nilai <= 69:
        return "Risiko Sedang", "medium"
    else:
        return "Risiko Tinggi", "high"


def rekomendasi(level):
    if level == "low":
        return [
            "Pertahankan pola hidup sehat",
            "Lakukan aktivitas fisik secara rutin",
            "Periksa gula darah secara berkala"
        ]
    elif level == "medium":
        return [
            "Kurangi konsumsi gula berlebih",
            "Perhatikan pola makan harian",
            "Mulai olahraga minimal 30 menit per hari"
        ]
    else:
        return [
            "Segera konsultasikan ke dokter",
            "Kontrol pola makan secara ketat",
            "Pantau kadar gula darah rutin"
        ]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    input_data = np.array([[
        float(data["pregnancies"]),
        float(data["glucose"]),
        float(data["bloodpressure"]),
        float(data["skinthickness"]),
        float(data["insulin"]),
        float(data["bmi"]),
        float(data["dpf"]),
        float(data["age"])
    ]])

    input_scaled = scaler.transform(input_data)

    prob = model.predict_proba(input_scaled)[0][1] * 100

    status, level = kategori_risiko(prob)
    saran = rekomendasi(level)

    return jsonify({
        "probability": round(prob, 2),
        "status": status,
        "level": level,
        "recommendation": saran
    })


if __name__ == "__main__":
    app.run(debug=True)