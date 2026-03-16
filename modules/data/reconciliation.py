def reconcile(df1,df2):

    result=df1.merge(df2,
                     how="outer",
                     indicator=True)

    return result[result["_merge"]!="both"]