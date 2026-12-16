import json
import sqlite3
import uuid

from pathlib import Path
from datetime import datetime, timezone

from src.data_loader import DataLoader
from src.session import SessionContext


DB_PATH = Path(__file__).resolve().parent.parent / "storage" / "sage.db"


class TechnicianTools:

    def __init__(
        self,
        session: SessionContext,
        loader: DataLoader,
        db_path=DB_PATH
    ):
        self.session = session
        self.loader = loader
        self.db_path = Path(db_path)
        self._pending_order = None

    @staticmethod
    def _records(df):
        return json.loads(
            df.to_json(orient="records")
        )

    # TOOL 1: Asset identification

    def get_asset_details(self, query: str):
        assets = self.loader.get_assets(
            self.session.tenant_id
        )

        query = query.strip().lower()

        if not query:
            return {"status": "invalid_query"}

        exact = assets[
            assets["asset_id"].str.lower() == query
        ]

        if not exact.empty:
            return {
                "status": "found",
                "assets": self._records(exact)
            }

        mask = (
            assets["name"].str.contains(
                query, case=False, na=False, regex=False
            )
            | assets["location"].str.contains(
                query, case=False, na=False, regex=False
            )
            | assets["asset_type"].str.contains(
                query, case=False, na=False, regex=False
            )
        )

        matches = assets[mask]

        if matches.empty:
            return {
                "status": "not_found",
                "message": "No matching authorized asset found."
            }

        return {
            "status": (
                "ambiguous" if len(matches) > 1 else "found"
            ),
            "assets": self._records(matches)
        }

    # TOOL 2: Maintenance history

    def search_work_order_history(
        self,
        asset_id: str,
        symptom: str = "",
        failure_code: str = "",
        limit: int = 20
    ):
        assets = self.loader.get_assets(
            self.session.tenant_id
        )

        if asset_id not in assets["asset_id"].values:
            return {
                "status": "not_found",
                "message": "No matching authorized asset found."
            }

        history = self.loader.get_work_orders(
            self.session.tenant_id
        )

        history = history[
            history["asset_id"] == asset_id
        ]

        if symptom:
            history = history[
                history["symptom"].str.contains(
                    symptom,
                    case=False,
                    na=False,
                    regex=False
                )
            ]

        if failure_code:
            history = history[
                history["failure_code"].str.upper()
                == failure_code.upper()
            ]

        history = history.sort_values(
            "reported_date", ascending=False
        )

        return {
            "status": "success",
            "total_matches": len(history),
            "work_orders": self._records(
                history.head(max(1, min(limit, 100)))
            )
        }

    # TOOL 3: Troubleshooting guide

    def get_troubleshooting_guide(
        self, asset_type: str
    ):
        guide = self.loader.get_guide(asset_type)

        if not guide:
            return {
                "status": "not_found",
                "message": "No troubleshooting guide available."
            }

        return {
            "status": "success",
            "asset_type": asset_type,
            "guide": guide
        }

    # TOOL 4: Spare parts inventory

    def check_spare_parts(
        self,
        part_no: str = "",
        asset_type: str = ""
    ):
        parts = self.loader.get_spare_parts(
            self.session.tenant_id
        )

        if not part_no and not asset_type:
            return {
                "status": "invalid_query",
                "message": "Provide a part number or asset type."
            }

        if part_no:
            parts = parts[
                parts["part_no"].str.upper()
                == part_no.upper()
            ]

        if asset_type:
            normalized = asset_type.lower().replace(
                "_", " "
            )

            parts = parts[
                parts["asset_type"]
                .str.lower()
                .str.replace("_", " ", regex=False)
                == normalized
            ]

        return {
            "status": (
                "not_found" if parts.empty else "success"
            ),
            "parts": self._records(parts)
        }

    # Work order preparation: no database write

    def get_downtime_summary(self, months: int = 6):
        import pandas as pd

        months = int(months)

        if not 1 <= months <= 12:
            return {
                "status": "error",
                "message": "Months must be between 1 and 12."
            }

        end_date = pd.Timestamp("2026-12-01")
        start_date = end_date - pd.DateOffset(months=months)

        df = self.loader.get_work_orders(
            self.session.tenant_id
        )

        df["reported_date"] = pd.to_datetime(
            df["reported_date"], errors="coerce"
        )

        df["downtime_hours"] = pd.to_numeric(
            df["downtime_hours"], errors="coerce"
        )

        df = df[
            (df["reported_date"] >= start_date)
            & (df["reported_date"] < end_date)
        ].dropna(subset=["downtime_hours"])

        totals = (
            df.groupby("asset_id")["downtime_hours"]
            .sum()
            .sort_values(ascending=False)
        )

        if totals.empty:
            return {"status": "not_found"}

        return {
            "status": "found",
            "start_date": str(start_date.date()),
            "end_date_exclusive": str(end_date.date()),
            "highest_downtime_asset": str(totals.index[0]),
            "highest_downtime_hours": float(totals.iloc[0]),
            "asset_totals": {
                str(asset): float(hours)
                for asset, hours in totals.items()
            }
        } 
    def prepare_work_order(
        self,
        asset_id: str,
        symptom: str,
        priority: str,
        suggested_cause: str
    ):
        self._pending_order = None

        assets = self.loader.get_assets(
            self.session.tenant_id
        )

        if asset_id not in assets["asset_id"].values:
            return {
                "status": "not_found",
                "message": "No matching authorized asset found."
            }

        priority = priority.strip().title()

        if priority not in {
            "Low", "Medium", "High", "Critical"
        }:
            return {"status": "invalid_priority"}

        if not symptom.strip():
            return {"status": "invalid_symptom"}

        self._pending_order = {
            "asset_id": asset_id,
            "symptom": symptom,
            "priority": priority,
            "suggested_cause": suggested_cause
        }

        return {
            "status": "confirmation_required",
            "summary": self._pending_order.copy(),
            "message": "Confirm before creating this work order."
        }

    def cancel_work_order(self):
        self._pending_order = None
        return {"status": "cancelled"}

    # TOOL 5: Confirmed work order creation

    def create_work_order(
        self,
        asset_id: str,
        symptom: str,
        priority: str,
        suggested_cause: str,
        *,
        confirmed_by_user: bool = False
    ):
        requested_order = {
            "asset_id": asset_id,
            "symptom": symptom,
            "priority": priority,
            "suggested_cause": suggested_cause
        }

        if (
            confirmed_by_user is not True
            or self._pending_order is None
            or requested_order != self._pending_order
        ):
            return {
                "status": "blocked",
                "message": "Explicit confirmation is required."
            }

        assets = self.loader.get_assets(
            self.session.tenant_id
        )

        if asset_id not in assets["asset_id"].values:
            return {"status": "blocked"}

        self.db_path.parent.mkdir(
            parents=True, exist_ok=True
        )

        wo_id = "SAGE-WO-" + uuid.uuid4().hex.upper()

        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS work_orders (
                    wo_id TEXT PRIMARY KEY,
                    tenant_id TEXT NOT NULL,
                    technician_id TEXT NOT NULL,
                    asset_id TEXT NOT NULL,
                    symptom TEXT NOT NULL,
                    priority TEXT NOT NULL,
                    suggested_cause TEXT,
                    status TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
            """)

            conn.execute("""
                INSERT INTO work_orders
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                wo_id,
                self.session.tenant_id,
                self.session.technician_id,
                asset_id,
                symptom,
                priority,
                suggested_cause,
                "Open",
                datetime.now(timezone.utc).isoformat()
            ))

        self._pending_order = None

        return {
            "status": "created",
            "wo_id": wo_id,
            "asset_id": asset_id
        }
