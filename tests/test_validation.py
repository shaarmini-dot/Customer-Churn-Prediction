
import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

import pandas as pd

from scripts.validation import validate_dataset

def test_validation():

    validate_dataset()

    df = pd.read_csv(
        "data/WA_Fn-UseC_-Telco-Customer-Churn.csv"
    )

    assert df.shape[0] > 0

    assert "Churn" in df.columns
