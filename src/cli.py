
import argparse

from src.data_loader import DataLoader
from src.session import create_session
from src.tools import TechnicianTools
from src.agent import SageAgent


def main():
    parser = argparse.ArgumentParser(
        description="SAGE Maintenance Assistant"
    )

    parser.add_argument(
        "--tenant", default="acme-steel"
    )

    parser.add_argument(
        "--technician", default="T-101"
    )

    args = parser.parse_args()

    loader = DataLoader()

    session = create_session(
        args.tenant,
        args.technician,
        loader
    )

    tools = TechnicianTools(session, loader)
    agent = SageAgent(tools)

    print("\n" + "=" * 55)
    print("SAGE | AI Maintenance Assistant")
    print("=" * 55)
    print(f"Tenant: {session.tenant_id}")
    print(f"Technician: {session.technician_id}")
    print("Type 'exit' to end the session.")
    print("=" * 55)

    while True:
        try:
            query = input("\nTechnician: ").strip()

            if query.lower() in {"exit", "quit"}:
                print("\nSAGE: Session ended.")
                break

            if not query:
                continue

            print("\nSAGE is processing...")

            response = agent.chat(query)

            print(f"\nSAGE: {response}")

        except (KeyboardInterrupt, EOFError):
            print("\nSAGE: Session ended.")
            break


if __name__ == "__main__":
    main()
