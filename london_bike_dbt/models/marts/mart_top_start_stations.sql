select
    start_station_id,
    start_station_name,
    count(*) as trip_count
from {{ ref('stg_bike_trips') }}
group by 1, 2
order by trip_count desc
limit 10