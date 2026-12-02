from pathlib import Path

import yaml
from login_with_tecnical_user import get_session
from manage_request import ManageRequest
from return_file import list_to_csv

CONFIG_PATH = Path(__file__).resolve().parent.parent / "data" / "credential.yaml"
OUTPUT_PATH = Path(__file__).resolve().parent.parent / "data" / "connection_test.csv"


def main() -> None:
    with CONFIG_PATH.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    info = config["informatica"]
    server_url = info.get("api_url") or info.get("base_url") or info["url"]

    print("Login...")
    session_id = get_session()
    print("Login completed")

    headers = {"Accept": "application/json", "INFA-SESSION-ID": session_id}
    manager = ManageRequest()
    print("getting all the connections...")

    connections = manager.get_all_id(server_url, headers)
    print(f"found {len(connections)} connections")

    results = manager.get_test_ith(server_url, connections, headers)

    output_path = list_to_csv(results, str(OUTPUT_PATH))
    print(f"CSV saved on: {output_path.resolve()}")


if __name__ == "__main__":
    main()
