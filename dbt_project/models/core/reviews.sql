-- Create a fact table with all reviews
{{ config(schema='core', materialized='table') }}

select
    row_number() over () as reviewID,  -- Generate unique surrogate key
    reviewerID,
    asin,
    reviewText,
    overall,
    summary,
    unixReviewTime,
    reviewTime,
    helpful
from {{ ref('staging_reviews') }}
where reviewerID is not null
  and asin is not null
