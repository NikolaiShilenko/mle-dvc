import os

import joblib
import pandas as pd
import yaml
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def fit_model():
    with open("params.yaml", "r", encoding="utf-8") as fd:
        params = yaml.safe_load(fd)

    data = pd.read_csv("data/initial_data.csv")

    cat_cols = data.select_dtypes(include="object").columns.tolist()
    num_cols = data.select_dtypes(["float"]).columns.tolist()

    preprocessor = ColumnTransformer(
        [
            (
                "cat",
                OneHotEncoder(drop=params["one_hot_drop"], sparse_output=False),
                cat_cols,
            ),
            ("num", StandardScaler(), num_cols),
        ],
        remainder="drop",
        verbose_feature_names_out=False,
    )

    model = LogisticRegression(C=params["C"], penalty=params["penalty"], max_iter=1000)

    pipeline = Pipeline(
        [
            ("preprocessor", preprocessor),
            ("model", model),
        ]
    )

    pipeline.fit(data, data[params["target_col"]])

    os.makedirs("models", exist_ok=True)
    with open("models/fitted_model.pkl", "wb") as fd:
        joblib.dump(pipeline, fd)


if __name__ == "__main__":
    fit_model()
