-- Convert 'helpful' string (e.g., [2, 3]) to PostgreSQL point (2, 3)
select
    reviewerID,
    asin,
    reviewerName,
    point(
        replace(
            replace(helpful::text, '[', '('), ']', ')'
        )
    ) AS helpful,
    reviewText,
    overall,
    summary,
    unixReviewTime,
    reviewTime
from {{ source('my_postgres_source', 'staging_reviews') }}
