
# Data Dictionary — London Hourly Weather

Source: Open-Meteo Forecast API (latitude 51.5074, longitude -0.1278)

| Column                   | Type     | Unit           | Cleaning Rule                                             |
| :----------------------- | :------- | :------------- | :-------------------------------------------------------- |
| `recorded_at`          | datetime | ISO-8601 (UTC) | Parsed via `pd.to_datetime`; invalid/duplicates dropped |
| `temperature_2m`       | float    | °C            | Coerced to numeric; `NaN` rows dropped                  |
| `relative_humidity_2m` | float    | %              | Coerced to numeric; `NaN` rows dropped                  |
| `wind_speed_10m`       | float    | km/h           | Coerced to numeric; `NaN` rows dropped                  |
