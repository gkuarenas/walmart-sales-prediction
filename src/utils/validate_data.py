import great_expectations as gx
from typing import Tuple, List

"""
    Data Validation:
    1. Ensure all columns are present (DONE)
    2. Datatypes of each column must match their expected dtype
"""

def validate_data(df) -> Tuple[bool, List[str]]:
    
    context = gx.get_context()

    data_source = context.data_sources.add_pandas("pandas") # GX reads data as pandas
    data_asset = data_source.add_dataframe_asset(name='pd dataframe asset')

    batch_definition = data_asset.add_batch_definition_whole_dataframe('batch definition')
    batch = batch_definition.get_batch(batch_parameters={'dataframe': df})

    # ===== Schema Validation ===== #
    suite = gx.ExpectationSuite("walmart-sales")

    cols = ["Store", 
            "Date",
            "Weekly_Sales",
            "Holiday_Flag",
            "Temperature",
            "Fuel_Price",
            "CPI",
            "Unemployment"]

    for col in cols:
        suite.add_expectation(gx.expectations.ExpectColumnToExist(column=col)) # Check if the columns exist in col

    # ===== Expect Column Values DType ===== #
    dtype_assign = {
        "Store": "int64",
        "Date": "object",
        "Weekly_Sales": "float64",
        "Holiday_Flag": "int64",
        "Temperature": "float64",
        "Fuel_Price": "float64",
        "CPI": "float64",
        "Unemployment": "float64"
    }

    for col, dtype in dtype_assign.items():
        suite.add_expectation(gx.expectations.ExpectColumnValuesToBeOfType(column=col, type_=dtype))

    
    # ===== Run Validation Suite ===== #
    results = batch.validate(suite)
    results_dict = results.to_json_dict()

    # ===== Process Results ===== #
    checks = results_dict.get('results')
    if checks is None:
        checks = [results_dict]
    
    failed_expectations: List[str] = []
    for r in checks:
        if not r.get('success', False):
            cfg = r.get('expectation_config', {}) or {}
            exp_type = cfg.get('expectation_type') or cfg.get('type') or 'unknown_expectation'
            failed_expectations.append(exp_type)
    
    total_checks = len(checks)
    passed_checks = sum(1 for r in checks if r.get('success', False))
    failed_checks = total_checks - passed_checks
    overall_success = bool(results_dict.get('success', False))

    if overall_success:
        print(f"Data validation PASSED: {passed_checks}/{total_checks} checks successful")
    else:
        print(f"Data validation FAILED: {failed_checks}/{total_checks} checks failed")
        print(f"Failed expectations: {failed_expectations}")

    return overall_success, failed_expectations
    