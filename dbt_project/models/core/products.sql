-- Create a table of unique product ASINs
{{ config(schema='core', materialized='table') }}

select distinct
    asin
from {{ ref('staging_reviews') }}
where asin is not null
