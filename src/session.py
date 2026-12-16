"""
SAGE - Session Management

Validates technician identity and tenant membership.
Maintains a fixed session context for agent tools.
"""

from dataclasses import dataclass
from uuid import uuid4

from src.data_loader import DataLoader


@dataclass(frozen=True)
class SessionContext:
    session_id: str
    tenant_id: str
    technician_id: str
    technician_name: str
    trade: str


def create_session(
    tenant_id: str,
    technician_id: str,
    data_loader: DataLoader,
) -> SessionContext:

    technicians = data_loader.get_technicians(tenant_id)

    matching = technicians[
        technicians["technician_id"] == technician_id
    ]

    if len(matching) != 1:
        raise PermissionError(
            "Technician is not authorized for this tenant."
        )

    technician = matching.iloc[0]

    return SessionContext(
        session_id=str(uuid4()),
        tenant_id=tenant_id,
        technician_id=technician_id,
        technician_name=technician["name"],
        trade=technician["trade"],
    )