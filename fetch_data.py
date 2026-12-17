import requests
import pandas as pd
from pathlib import Path

data_path = Path(__file__).parent/"DATA"/"raw.csv"
data_path.parent.mkdir(parents=True, exist_ok=True)

URL = "https://api.github.com/orgs/python/repos"     # <- CHANGE to your choice from Step 1
PARAMS = {"per_page": 100}
RECORDS_KEY = None  

RENAME = {}
KEEP = ["id", "node_id", "name", "full_name", "private", "description"]     # <- your columns
MUST_HAVE = ["id", "full_name"]

def get_data(url, params):
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        response.raise_for_status()
        return None
    

def make_table(data, records_key):
    if records_key:
        data = data[records_key]
    df = pd.DataFrame(data)
    return df

def tidy_data(df):
    df = df.rename(columns=RENAME)
    df = df[KEEP]
    df = df.dropna(subset=MUST_HAVE)
    return df

def save_data(df, path):
    df.to_csv(path, index=False)
    print(f"Data saved to {path}")

if __name__ == "__main__":
    data = get_data(URL, PARAMS)
    print(f"Fetched {len(data)} records")
    df = make_table(data, RECORDS_KEY)
    df = tidy_data(df)
    save_data(df, data_path)
    print(df.head())