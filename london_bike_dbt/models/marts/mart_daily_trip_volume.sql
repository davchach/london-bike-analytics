select
    trip_date,
    count(*) as trip_count
from {{ ref('stg_bike_trips') }}
group by 1
order by 1