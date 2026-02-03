import great_expectations as gx
from typing import Tuple, List

"""
    Data Validation:
    1. Ensure all columns are present
    2. Datatypes of each column must match their expected dtype
"""

def validate_data(df) -> Tuple[bool, List[str]]:
    
    context = gx.get_context()