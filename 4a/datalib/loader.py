import pandas as pd

def load_csv(filepath):
  csv = pd.read_csv(filepath, dtype=str)
  return csv.to_dict(orient="records")
