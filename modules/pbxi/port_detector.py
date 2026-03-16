import os

def find_powerbi_port():

    base=os.path.expanduser(
    "~/AppData/Local/Microsoft/Power BI Desktop/AnalysisServicesWorkspaces")

    for workspace in os.listdir(base):

        port=os.path.join(base,workspace,"Data","msmdsrv.port.txt")

        if os.path.exists(port):

            with open(port) as f:
                return f.read().strip()