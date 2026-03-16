import pandas as pd

def compare_kpis(py_kpis,pbi_kpis):

    df = pd.DataFrame({
        "Metric": py_kpis.keys(),
        "Python": py_kpis.values(),
        "PowerBI": pbi_kpis.values()
    })

    df["Difference"] = df["Python"]-df["PowerBI"]

    df["Match"] = df["Difference"]==0

    return df