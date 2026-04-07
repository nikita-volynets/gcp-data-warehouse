select
    id,
    title,
    state,
    created_at,
    user_login
from {{ source('raw', 'github_issues') }}