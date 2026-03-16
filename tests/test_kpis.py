import pandas as pd
from modules.kpi.kpi_calculator import calculate_kpis

def test_kpis():

    df=pd.DataFrame({
        "ActionID":["A","B","LOG"],
        "UPN":["u1","u1","u2"]
    })

    res=calculate_kpis(df)

    assert res["TotalActions"]==2