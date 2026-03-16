def user_action_counts(df):

    return df.groupby("UserUPN").size().reset_index(name="Actions")