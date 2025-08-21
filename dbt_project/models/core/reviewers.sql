-- Create a table of unique reviewers
{{ config(schema='core', materialized='table') }}

select distinct
    reviewerID,
    reviewerName
from {{ ref('staging_reviews') }}
where reviewerID is not null
