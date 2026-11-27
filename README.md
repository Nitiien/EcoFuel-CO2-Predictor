# EcoFuel — Vehicle CO2 Emission Predictor

A machine learning web application that estimates vehicle tailpipe CO2 emissions (`g/km`) from engine displacement (`L`) using an Ordinary Least Squares Linear Regression model trained on certified fuel consumption telemetry.

---

## Overview

EcoFuel pairs a lightweight Flask inference backend with a custom dark-mode telemetry dashboard (**Cinematic Precision** UI) to make emissions screening fast and intuitive. Users can adjust engine displacement interactively, benchmark against real vehicle classes from the dataset, inspect the linear regression curve in real time, and generate structured emission reports.

---

## Key Features

- **Real-Time CO2 Inference**: Instant prediction updates via slider, numeric input, or vehicle presets (`1.4L Compact`, `2.0L Sedan`, `3.5L SUV`, `5.3L Truck`).
- **Interactive Regression Telemetry**: Live SVG visualization plotting `CO2 = 39.25 × Engine + 124.69` with dynamic prediction markers and fleet baseline comparisons.
- **Efficiency Tier Classification**: Automatically categorizes emissions into **Low** (`< 180 g/km`), **Moderate** (`180–249 g/km`), or **High** (`≥ 250 g/km`) with actionable guidance.
- **Full Diagnostic Reports**: Dedicated server-rendered report view (`POST /`) comparing predicted output against the 1,067-vehicle fleet mean (`256 g/km`).
- **REST JSON API**: Clean `POST /api/predict` endpoint for programmatic integration.

---

## Tech Stack

- **Backend**: Python, Flask
- **Machine Learning**: scikit-learn (`LinearRegression`)
- **Frontend**: HTML5, Tailwind CSS, Vanilla JavaScript, Jinja2 templates, Manrope & Inter typography
- **Dataset**: `FuelConsumptionCo2.csv` (1,067 vehicle records)

---

## Project Structure

```text
EcoFuel-CO2-Predictor/
├── main.py                     # Flask application, routes, and model inference
├── model.pkl                   # Serialized scikit-learn LinearRegression model
├── FuelConsumptionCo2.csv      # Reference dataset (1,067 certified vehicles)
├── requirements.txt            # Python dependencies
├── templates/
│   ├── index.html              # Interactive CO2 telemetry dashboard
│   └── result.html             # Server-rendered emission diagnostic report
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.10+
- `pip`

### Installation & Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/Nitiien/EcoFuel-CO2-Predictor.git
   cd EcoFuel-CO2-Predictor
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the Flask server**
   ```bash
   python main.py
   ```
   By default, the server starts on port `5001` (override with `PORT=<port>` if needed).

4. **Open in browser**
   ```text
   http://127.0.0.1:5001
   ```

---

## API Reference

### `GET /`
Renders the interactive EcoFuel CO2 prediction dashboard populated with summary metrics and sample vehicles from `FuelConsumptionCo2.csv`.

### `POST /`
Accepts form field `Engine` (`float`, engine displacement in Liters) and renders `result.html` with the rounded CO2 prediction (`EMI`), exact prediction, emission tier, and fleet baseline.

### `POST /api/predict`
JSON inference endpoint for live predictions.

**Request**
```json
{
  "engine": 2.0
}
```

**Response (`200 OK`)**
```json
{
  "engine": 2.0,
  "co2": 203,
  "exact_co2": 203.2,
  "tier": {
    "tier": "Moderate",
    "color": "#50d8e9",
    "status": "Standard fleet range",
    "recommendation": "Balanced output. Consider hybrid powertrains or eco-tuning to reduce fuel burn by 12-18%."
  }
}
```

---

## Model & Dataset Details

- **Dataset**: `FuelConsumptionCo2.csv` (`1,067` vehicles, mean engine size `3.3 L`, mean CO2 emissions `256 g/km`).
- **Features & Target**: Predicts `CO2EMISSIONS` (`g/km`) from `ENGINESIZE` (`L`).
- **Learned Parameters**: Slope `39.2531 g/km` per Liter, Intercept `124.6904 g/km`.

---

## License

This project is open-source and available under the MIT License.
