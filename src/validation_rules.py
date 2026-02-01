def validate_amounts(db_df, api_df):
    merged = db_df.merge(api_df, on="transaction_id", suffixes=("_db", "_api"))
    mismatches = merged[merged["amount_db"] != merged["amount_api"]]
    return mismatches

def validate_no_nulls(df):
    return df.isnull().sum()
