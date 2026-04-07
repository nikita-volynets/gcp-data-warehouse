select
    date(created_at) as created_date,
    count(*) as issues_count
from {{ ref('stg_github_issues') }}
group by 1
order by 1