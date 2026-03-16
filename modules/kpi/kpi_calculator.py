def calculate_kpis(df):

    df_no_log = df[df["ActionID"] != "LOG"]

    total_actions = len(df_no_log)

    total_users = df["UserUPN"].count()

    unique_users = df["UserUPN"].nunique()

    actions_per_user = (
        total_actions / unique_users
        if unique_users else 0
    )

    return {
        "TotalActions": total_actions,
        "TotalUsers": total_users,
        "UniqueUsers": unique_users,
        "ActionsPerUser": round(actions_per_user,2)
    }