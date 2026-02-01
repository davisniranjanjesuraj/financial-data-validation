from src.db_utils import fetch_db_transactions
from src.api_utils import fetch_api_transactions
from src.ui_utils import fetch_ui_transactions
from src.validation_rules import validate_amounts, validate_no_nulls

def test_db_vs_api_amounts():
    db_df = fetch_db_transactions()
    api_df = fetch_api_transactions()

    mismatches = validate_amounts(db_df, api_df)
    assert mismatches.empty, "Mismatch found between DB and API data"

def test_db_no_nulls():
    db_df = fetch_db_transactions()
    nulls = validate_no_nulls(db_df)
    assert nulls.sum() == 0, "Null values found in DB data"

def test_ui_vs_db_records():
    db_df = fetch_db_transactions()
    ui_df = fetch_ui_transactions()

    assert set(ui_df["transaction_id"]).issubset(
        set(db_df["transaction_id"])
    ), "UI has transactions not present in DB"
