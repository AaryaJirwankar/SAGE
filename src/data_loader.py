"""
SAGE - Data Access Layer

Loads the supplied maintenance datasets and provides
tenant-scoped access to company-specific records.
"""

import json
from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
GUIDES_DIR = DATA_DIR / "guides"


class DataLoader:

    def __init__(self):
        self._assets = self._load_csv("assets.csv")
        self._work_orders = self._load_csv("work_orders.csv")
        self._spare_parts = self._load_csv("spare_parts.csv")
        self._technicians = self._load_csv("technicians.csv")
        self._failure_codes = self._load_csv("failure_codes.csv")
        self._tenants = self._load_json("tenants.json")

    @staticmethod
    def _load_csv(filename):
        path = DATA_DIR / filename
        df = pd.read_csv(path)
        return df.astype(object).where(pd.notna(df), None)

    @staticmethod
    def _load_json(filename):
        path = DATA_DIR / filename

        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def _validate_tenant(self, tenant_id):
        if not any(
            tenant["tenant_id"] == tenant_id
            for tenant in self._tenants
        ):
            raise ValueError("Invalid tenant ID")

    def _filter_by_tenant(self, dataframe, tenant_id):
        self._validate_tenant(tenant_id)

        return dataframe[
            dataframe["tenant_id"] == tenant_id
        ].copy()

    def get_assets(self, tenant_id):
        return self._filter_by_tenant(
            self._assets, tenant_id
        )

    def get_work_orders(self, tenant_id):
        return self._filter_by_tenant(
            self._work_orders, tenant_id
        )

    def get_spare_parts(self, tenant_id):
        return self._filter_by_tenant(
            self._spare_parts, tenant_id
        )

    def get_technicians(self, tenant_id):
        return self._filter_by_tenant(
            self._technicians, tenant_id
        )

    def get_failure_codes(self):
        return self._failure_codes.copy()

    def get_guide(self, asset_type):
        guide_files = {
            "centrifugal_pump": "centrifugal_pump.md",
            "air_compressor": "air_compressor.md",
            "belt_conveyor": "belt_conveyor.md",
            "air_handling_unit": "air_handling_unit.md",
            "steam_boiler": "steam_boiler.md",
        }

        normalized_type = (
            asset_type.strip().lower().replace(" ", "_")
        )

        filename = guide_files.get(normalized_type)

        if filename is None:
            return None

        path = GUIDES_DIR / filename

        if not path.is_file():
            return None

        return path.read_text(encoding="utf-8")