-- Aggregate review data per product (total count, average rating, avg helpfulness)
select
    asin,
    count(*) as total_reviews,
    avg(overall) as avg_overall,
    point(avg(helpful[0]), avg(helpful[1])) AS avg_helpful  -- helpful[0]=helpful votes, helpful[1]=total votes
from {{ ref('reviews') }}
group by asin
