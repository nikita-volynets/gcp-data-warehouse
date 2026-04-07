import requests
import pandas as pd
from google.cloud import bigquery

# 1. Extract from GitHub API
url = "https://api.github.com/repos/dbt-labs/dbt-core/issues"
response = requests.get(url)
data = response.json()

# 2. Convert to table
df = pd.json_normalize(data)
df.columns = df.columns.str.replace('.', '_')

# 3. Load to BigQuery
client = bigquery.Client(project="brave-theater-492621-e3")

table_id = "brave-theater-492621-e3.raw.github_issues"  # ← replace this

job = client.load_table_from_dataframe(df, table_id)
job.result()

print("Loaded to BigQuery!")