-- day 2 swaps this source for the real REES46 sample
with source as (

    select * from {{ ref('sample_events') }}

),

cleaned as (

    select
        -- raw times look like '2019-11-01 00:00:02 UTC', drop the suffix before parsing
        cast(replace(event_time, ' UTC', '') as timestamp) as event_at,
        event_type,
        cast(product_id as bigint) as product_id,
        cast(category_id as bigint) as category_id,
        nullif(trim(category_code), '') as category_code,
        nullif(trim(brand), '') as brand,
        cast(price as double) as price,
        cast(user_id as bigint) as user_id,
        user_session as session_id
    from source

)

-- distinct because the raw export repeats some rows
select distinct * from cleaned
