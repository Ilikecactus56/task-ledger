import json
from datetime import date
from pathlib import Path
import requests

LONDON_WEATHER_URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=51.5074&longitude=-0.1278"
    "&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m"
    "&past_days=7"
)

def fetch_weather_json(
    cache_dir: Path = Path("data/raw"),
    url: str = LONDON_WEATHER_URL,
) -> dict:
    """Fetch London hourly weather JSON, using today's local cache if present."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    cache_file = cache_dir / f"london_weather_{date.today().isoformat()}.json"

    if cache_file.exists():
        return json.loads(cache_file.read_text(encoding="utf-8"))

    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    data = resp.json()

    cache_file.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return data