# Data Dictionary

## Raw trips dataset

| Column | Description | Expected Type | Notes |
|---|---|---|---|
| Number | Unique trip identifier | INTEGER | Primary identifier of the trip |
| Start date | Trip start timestamp | TIMESTAMP | Needs parsing from text to datetime |
| Start station number | Start station identifier | INTEGER | Can be used for grouping and clustering |
| End date | Trip end timestamp | TIMESTAMP | Needs parsing from text to datetime |
| End station | End station name | STRING | Categorical field |
| End station number | End station identifier | INTEGER | Can be used for grouping |
| Start station | Start station name | STRING | Categorical field |
| Bike number | Bike identifier | INTEGER | Can be useful for operational analysis |
| Bike model | Bike type/model | STRING | Example values: CLASSIC, PBSC_EBIKE |
| Total duration | Human-readable trip duration | STRING | Not ideal for analytics, mostly descriptive |
| Total duration (ms) | Trip duration in milliseconds | INTEGER | Best field for duration-based analysis |

## Recommended analytical fields

- trip_id
- start_timestamp
- end_timestamp
- start_station_id
- start_station_name
- end_station_id
- end_station_name
- bike_id
- bike_model
- trip_duration_ms
- trip_duration_min
- trip_date
- trip_year
- trip_month
- trip_week
- trip_day

## Notes

- `Start date` and `End date` should be converted to timestamp.
- `Total duration (ms)` should be used instead of `Total duration` for calculations.
- `Number` should be treated as the unique trip key.