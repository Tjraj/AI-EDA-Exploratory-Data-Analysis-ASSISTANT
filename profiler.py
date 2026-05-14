import pandas as pd
import json

def profile_dataset(filepath):
    if filepath.endswith(".xlsx") or filepath.endswith(".xls"):
        df = pd.read_excel(filepath)
    else:
        df = pd.read_csv(filepath, encoding='latin1')

    summary = {}
    summary["shape"] = df.shape
    summary["columns"] = list(df.columns)
    summary["dtypes"] = df.dtypes.astype(str).to_dict()
    summary["null_counts"] = df.isnull().sum().to_dict()

    numeric_df = df.select_dtypes(include="number")
    if not numeric_df.empty:
        summary["numeric_stats"] = numeric_df.describe().round(2).to_dict()
    else:
        summary["numeric_stats"] = {}

    if len(numeric_df.columns) > 1:
        corr = numeric_df.corr().unstack()
        corr = corr[corr.abs() < 1].dropna().sort_values(ascending=False)
        summary["top_correlations"] = {str(k): round(v, 3) for k, v in corr.head(5).items()}
    else:
        summary["top_correlations"] = {}

    summary["sample_rows"] = df.head(3).to_dict()
    return df, summary