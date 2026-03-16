# Power BI Validator Framework

## Install

pip install -r requirements.txt

## Run CLI

python validator_cli.py validate

## Scan PBIX model

python validator_cli.py scan-pbix

## Launch dashboard

python validator_cli.py run-dashboard

## extra notes  


python validator_cli.py validate

streamlit run dashboards/dashboard.py

python -m tests.test_kpis
python -m streamlit run dashboards/dashboard.py