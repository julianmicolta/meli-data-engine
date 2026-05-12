from dagster import Definitions, load_assets_from_modules
from dagster_dbt import DbtCliResource
from . import assets
import os

all_assets = load_assets_from_modules([assets])

defs = Definitions(
    assets=all_assets,
    resources={
        "dbt": DbtCliResource(project_dir=os.fspath(assets.DBT_PROJECT_DIR)),
    }
)
