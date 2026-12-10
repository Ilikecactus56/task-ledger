import pandas as pd

NUMERIC_COLS = ["temperature_2m", "relative_humidity_2m", "wind_speed_10m"]

def clean_weather(raw: dict) -> pd.DataFrame:
    """Convert raw Open-Meteo JSON into a validated, deduplicated DataFrame."""
    hourly = raw["hourly"]
    df = pd.DataFrame({
        "recorded_at": hourly["time"],
        "temperature_2m": hourly["temperature_2m"],
        "relative_humidity_2m": hourly["relative_humidity_2m"],
        "wind_speed_10m": hourly["wind_speed_10m"],
    })

    # Parse timestamps and force numeric types (bad values become NaN)
    df["recorded_at"] = pd.to_datetime(df["recorded_at"], errors="coerce")
    for col in NUMERIC_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Drop invalid/missing rows and duplicate timestamps
    df = df.dropna(subset=["recorded_at", *NUMERIC_COLS])
    df = df.drop_duplicates(subset=["recorded_at"]).sort_values("recorded_at")

    return df.reset_index(drop=True)