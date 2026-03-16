import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import click
from modules.data.sqlite_loader import load_actions
from modules.kpi.kpi_calculator import calculate_kpis



@click.group()
def cli():
    pass

@cli.command()
@click.option("--db", default="data/sample_actions.db")
def validate(db):

    df = load_actions(db)

    kpis = calculate_kpis(df)

    print("\nKPI Results\n")

    for k,v in kpis.items():
        print(f"{k}: {v}")

@cli.command()
def scan_pbix():

    from modules.pbxi.port_detector import find_powerbi_port
    from modules.pbxi.model_scanner import scan_model

    port = find_powerbi_port()

    model = scan_model(port)

    print(model)

@cli.command()
def run_dashboard():

    import os
    os.system("streamlit run dashboards/dashboard.py")

if __name__ == "__main__":
    cli()