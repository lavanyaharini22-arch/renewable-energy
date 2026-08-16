"""Realistic mock data generators for the RENEWAI dashboard (no external calls)."""
import numpy as np
import pandas as pd


def _rng(seed=7):
    return np.random.default_rng(seed)


def generate_energy_timeseries(days: int = 14, freq_per_day: int = 24, seed: int = 7) -> pd.DataFrame:
    rng = _rng(seed)
    n = days * freq_per_day
    t = np.arange(n)
    hour = t % freq_per_day

    # Solar: bell curve centered at midday, zero at night, with cloud noise
    solar_shape = np.clip(np.sin((hour - 6) / 12 * np.pi), 0, None) ** 1.4
    cloud_factor = 1 - 0.35 * rng.random(n) * (rng.random(n) > 0.75)
    solar = 480 * solar_shape * cloud_factor + rng.normal(0, 6, n)
    solar = np.clip(solar, 0, None)

    # Wind: semi-random with autocorrelated gusts
    wind_base = 180 + 90 * np.sin(t / 30) + rng.normal(0, 25, n)
    gusts = np.convolve(rng.normal(0, 40, n), np.ones(5) / 5, mode="same")
    wind = np.clip(wind_base + gusts, 15, None)

    actual = solar + wind
    # Prediction = actual + small physics-consistent error
    noise = rng.normal(0, actual.std() * 0.06, n)
    predicted = actual + noise
    confidence = np.clip(94 - np.abs(noise) / (actual.std() + 1e-6) * 40 + rng.normal(0, 2, n), 55, 99.5)

    timestamps = pd.date_range(end=pd.Timestamp.now().floor("h"), periods=n, freq="h")

    df = pd.DataFrame(
        {
            "timestamp": timestamps,
            "solar_kw": solar.round(2),
            "wind_kw": wind.round(2),
            "actual_kw": actual.round(2),
            "predicted_kw": predicted.round(2),
            "confidence_pct": confidence.round(1),
            "temperature_c": (22 + 8 * np.sin(t / 24 * 2 * np.pi / 1.0 + 1) + rng.normal(0, 1.5, n)).round(1),
            "irradiance_wm2": (solar_shape * 950 + rng.normal(0, 15, n)).clip(0).round(1),
            "wind_speed_ms": (wind / 12 + rng.normal(0, 0.6, n)).clip(0).round(2),
            "cloud_cover_pct": (100 * (1 - cloud_factor)).clip(0, 100).round(1),
            "humidity_pct": (55 + 20 * rng.random(n)).round(1),
        }
    )
    return df


def generate_anomalies(df: pd.DataFrame, seed: int = 11, n_anomalies: int = 9) -> pd.DataFrame:
    rng = _rng(seed)
    idx = rng.choice(len(df), size=n_anomalies, replace=False)
    idx.sort()
    severities = rng.choice(["Normal", "Warning", "Critical"], size=n_anomalies, p=[0.15, 0.55, 0.30])
    rows = []
    for i, sev in zip(idx, severities):
        base_score = {"Normal": 0.15, "Warning": 0.45, "Critical": 0.8}[sev]
        rows.append(
            {
                "timestamp": df.iloc[i]["timestamp"],
                "anomaly_score": round(float(np.clip(base_score + rng.normal(0, 0.08), 0, 1)), 3),
                "physics_residual": round(float(np.clip(base_score * 1.1 + rng.normal(0, 0.1), 0, 1.3)), 3),
                "prediction_residual": round(float(np.clip(base_score * 0.9 + rng.normal(0, 0.12), 0, 1.3)), 3),
                "severity": sev,
                "sensor": rng.choice(["Solar Array 3", "Wind Turbine 7", "Grid Inverter 2", "Battery Bank 1", "Solar Array 1"]),
            }
        )
    return pd.DataFrame(rows)


def model_performance_table() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {"Model": "Baseline (Persistence)", "MAE": 41.2, "RMSE": 58.9, "R2": 0.71, "MAPE": 12.4, "Precision": 0.68, "Recall": 0.64, "F1": 0.66},
            {"Model": "Transformer", "MAE": 24.6, "RMSE": 33.1, "R2": 0.89, "MAPE": 7.1, "Precision": 0.85, "Recall": 0.83, "F1": 0.84},
            {"Model": "PINN", "MAE": 22.8, "RMSE": 30.5, "R2": 0.91, "MAPE": 6.6, "Precision": 0.87, "Recall": 0.86, "F1": 0.865},
            {"Model": "Hybrid PINN + Transformer", "MAE": 15.3, "RMSE": 21.4, "R2": 0.965, "MAPE": 4.2, "Precision": 0.94, "Recall": 0.93, "F1": 0.935},
        ]
    )


def feature_importance() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "feature": ["Solar Irradiance", "Wind Speed", "Temperature", "Cloud Cover", "Humidity"],
            "importance": [0.34, 0.27, 0.18, 0.13, 0.08],
        }
    ).sort_values("importance", ascending=False)


def correlation_matrix(df: pd.DataFrame) -> pd.DataFrame:
    cols = ["solar_kw", "wind_kw", "temperature_c", "irradiance_wm2", "wind_speed_ms", "cloud_cover_pct", "humidity_pct"]
    return df[cols].corr().round(2)


def system_status() -> list:
    return [
        {"name": "AI Model Status", "status": "online", "detail": "Hybrid PINN+Transformer v2.3 serving"},
        {"name": "Dataset Status", "status": "online", "detail": "18,420 records synced"},
        {"name": "Training Status", "status": "online", "detail": "Last run 4h ago \u00b7 loss 0.0138"},
        {"name": "Prediction Engine", "status": "online", "detail": "Avg latency 42ms"},
        {"name": "Anomaly Engine", "status": "warning", "detail": "2 unresolved warnings"},
        {"name": "Physics Engine", "status": "online", "detail": "Residual within tolerance"},
    ]


def dataset_preview(df: pd.DataFrame, n: int = 12) -> pd.DataFrame:
    return df.tail(n).reset_index(drop=True)
