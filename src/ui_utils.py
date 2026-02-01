import json
import pandas as pd

def fetch_ui_transactions():
    with open("ui/ui_data.json") as f:
        data = json.load(f)
    return pd.DataFrame(data)
