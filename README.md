# EcoFuel — CO2 Emission Prediction

A machine learning web application that predicts vehicle CO2 emissions (`g/km`) from engine displacement (`L`) using Linear Regression trained on `FuelConsumptionCo2.csv` (1,067 vehicle records).

## Architecture

- **Backend**: Flask (`main.py`) serving `model.pkl` (`LinearRegression` on `ENGINESIZE` -> `CO2EMISSIONS`)
  - `GET /` — Interactive prediction command dashboard
  - `POST /` — Form submission returning the rendered prediction result (`result.html`)
  - `POST /api/predict` — JSON inference endpoint for live dashboard updates
- **Frontend**: Custom dark-mode interface built with Tailwind CSS, Manrope & Inter typography, and interactive SVG telemetry charts.

## Quick Start

```bash
pip install -r requirements.txt
python main.py
```

Open `http://127.0.0.1:5001` in your browser.
