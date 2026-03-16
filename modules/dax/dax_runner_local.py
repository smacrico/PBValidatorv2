import os
os.environ["PATH"] += r";C:\Program Files\Microsoft.NET\ADOMD.NET\160"

import os
os.environ["PATH"] += r";C:\Program Files\Microsoft Power BI Desktop\bin"

from pyadomd import Pyadomd
import pandas as pd

def run_dax(port,query):

    conn=f"Provider=MSOLAP;Data Source=localhost:{port}"

    with Pyadomd(conn) as c:

        with c.cursor().execute(query) as cur:

            df=pd.DataFrame(
                cur.fetchall(),
                columns=[col.name for col in cur.description]
            )

    return df