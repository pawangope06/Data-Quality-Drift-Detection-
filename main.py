from src.load_data import load_data
from src.great_expectations_validation import run_ge_validation
from src.evidently_drift import run_evidently_drift

# Step 1: Load Data
train_df, test_df = load_data()

# Step 3: Great Expectations Validation
run_ge_validation(train_df, test_df)

# Step 4: Evidently Drift Detection
run_evidently_drift(train_df, test_df)
