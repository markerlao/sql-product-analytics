select *
from {{ ref('stg_events') }}
where price < 0
