# RENEWAI \u2014 Physics-Informed Renewable Intelligence

A premium violet/purple, futuristic Streamlit dashboard for a renewable-energy
forecasting platform combining Transformer-based deep learning with
Physics-Informed Neural Networks (PINN). Built from a design spec calling for
a dark violet glassmorphism theme, local (offline-safe) illustrations, and a
full multi-page analytics experience.

## Features

- **Login / Registration** \u2014 glassmorphism auth screen with local JSON-backed
  accounts (demo login: `demo@renewai.ai` / `demo1234`)
- **Dashboard** \u2014 hero section, live-style metrics, actual vs predicted chart
- **Overview** \u2014 quick-glance cards for solar, wind, output, AI prediction,
  physics consistency, anomalies
- **Forecasting** \u2014 adjustable horizon, confidence bands, confidence trend
- **Anomaly Detection** \u2014 severity-scored timeline and event table
- **Physics-Informed Analysis** \u2014 solar/wind physics equations, residuals
- **Transformer Analysis** \u2014 architecture pipeline + attention heatmap
- **Explainable AI** \u2014 feature importance + natural-language explanation
- **Dataset Explorer** \u2014 stats, correlation matrix, distributions
- **Model Performance** \u2014 Baseline / Transformer / PINN / Hybrid comparison
- **System Monitoring** \u2014 control-center status grid + event log
- **About** \u2014 project summary

## Offline-safe by design

All illustrations in `assets/images/` are generated locally with Pillow
(see `scripts/generate_assets.py`) \u2014 no external image URLs, no internet
connection required to run the app.

## Running locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open the URL Streamlit prints (usually `http://localhost:8501`).

## Regenerating illustrations (optional)

The PNGs are already included, but you can regenerate them any time:

```bash
python scripts/generate_assets.py
```

## Project structure

```
renewai/
├── app.py                     # Login / Registration entrypoint
├── pages/                     # Multi-page Streamlit app (sidebar nav)
├── utils/
│   ├── styling.py              # Violet theme CSS + helpers
│   ├── mock_data.py            # Realistic mock energy/model data
│   ├── auth.py                 # Local session-based auth
│   └── layout.py               # Shared page shell (auth guard + sidebar)
├── assets/images/               # Locally generated illustrations
├── scripts/generate_assets.py  # Regenerates all illustrations
├── .streamlit/config.toml      # Dark violet Streamlit theme
└── requirements.txt
```

## Notes

- Authentication is a lightweight local demo implementation (SHA-256 salted
  hashes in a JSON file) intended for project demos/viva, not production use.
- All data (energy timeseries, anomalies, model metrics) is realistically
  simulated \u2014 swap in `utils/mock_data.py` for real sensor/model pipelines.
