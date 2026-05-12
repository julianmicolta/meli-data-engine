from dagster import asset
from dagster_dbt import DbtCliResource, dbt_assets
from pathlib import Path
import os

# Importación directa gracias al modo editable
from src.data_pipeline.ingest import run_ingestion

# Rutas para dbt
DBT_PROJECT_DIR = Path(__file__).resolve().parent.parent.parent.parent.parent / "dbt_meli"

@asset(group_name="raw_assets")
def meli_raw_inventory():
    run_ingestion()
    return "OK ingestion raw meli"

@dbt_assets(manifest=DBT_PROJECT_DIR.joinpath("target", "manifest.json"))
def meli_dbt_assets(context, dbt: DbtCliResource):
    yield from dbt.cli(["build"], context=context).stream()