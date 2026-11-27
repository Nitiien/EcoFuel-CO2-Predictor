from flask import Flask, jsonify, render_template, request
import csv
import os
import pickle

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")
DATASET_PATH = os.path.join(BASE_DIR, "FuelConsumptionCo2.csv")

with open(MODEL_PATH, "rb") as file:
    regr = pickle.load(file)


def classify_emission(co2_g_km: float) -> dict:
    """Return an efficiency tier and guidance for a predicted CO2 value."""
    if co2_g_km < 180:
        return {
            "tier": "Low",
            "color": "#E5FD17",
            "status": "Optimal range",
            "recommendation": "Meets strict urban low-emission thresholds. Ideal for daily commuting fleets.",
        }
    if co2_g_km < 250:
        return {
            "tier": "Moderate",
            "color": "#50d8e9",
            "status": "Standard fleet range",
            "recommendation": "Balanced output. Consider hybrid powertrains or eco-tuning to reduce fuel burn by 12-18%.",
        }
    return {
        "tier": "High",
        "color": "#ffb689",
        "status": "Above target threshold",
        "recommendation": "High displacement footprint. Evaluate downsizing or route optimization to lower fleet emissions.",
    }


def load_dataset_summary() -> dict:
    """Read key summary metrics and representative vehicles from FuelConsumptionCo2.csv."""
    if not os.path.exists(DATASET_PATH):
        return {"count": 1067, "avg_co2": 256, "avg_engine": 3.3, "samples": []}

    total_co2 = 0.0
    total_engine = 0.0
    count = 0
    samples = []
    seen_classes = set()

    with open(DATASET_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                eng = float(row["ENGINESIZE"])
                co2 = float(row["CO2EMISSIONS"])
            except (KeyError, ValueError):
                continue
            total_engine += eng
            total_co2 += co2
            count += 1
            vclass = row.get("VEHICLECLASS", "")
            if vclass not in seen_classes and len(samples) < 6:
                seen_classes.add(vclass)
                samples.append({
                    "make": row.get("MAKE", ""),
                    "model": row.get("MODEL", ""),
                    "vclass": vclass,
                    "engine": eng,
                    "cylinders": row.get("CYLINDERS", ""),
                    "fuel_comb": row.get("FUELCONSUMPTION_COMB", ""),
                    "co2": int(round(co2)),
                })

    return {
        "count": count,
        "avg_co2": round(total_co2 / count) if count else 256,
        "avg_engine": round(total_engine / count, 1) if count else 3.3,
        "samples": samples,
    }


DATASET_SUMMARY = load_dataset_summary()


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        myDict = request.form
        engine = float(myDict["Engine"])
        input_size = [engine]
        test_y_ = regr.predict([input_size])[0][0]
        emi = round(test_y_)
        tier = classify_emission(test_y_)
        return render_template(
            "result.html",
            EMI=emi,
            engine=engine,
            exact_emi=round(float(test_y_), 2),
            tier=tier,
            summary=DATASET_SUMMARY,
        )
    return render_template("index.html", summary=DATASET_SUMMARY)


@app.route("/api/predict", methods=["POST"])
def api_predict():
    data = request.get_json(silent=True) or request.form
    try:
        engine = float(data.get("Engine", data.get("engine", 0)))
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid engine size value."}), 400

    if engine <= 0 or engine > 15:
        return jsonify({"error": "Engine size must be between 0.1L and 15.0L."}), 400

    test_y_ = float(regr.predict([[engine]])[0][0])
    emi = round(test_y_)
    tier = classify_emission(test_y_)
    return jsonify({
        "engine": engine,
        "co2": emi,
        "exact_co2": round(test_y_, 2),
        "tier": tier,
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5001))
    app.run(debug=True, port=port, use_reloader=False)
