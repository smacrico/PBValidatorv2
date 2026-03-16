import networkx as nx

def build_dependency_graph(rel_df):

    g=nx.DiGraph()

    for _,row in rel_df.iterrows():

        g.add_edge(
            row["FromTable"],
            row["ToTable"]
        )

    return g