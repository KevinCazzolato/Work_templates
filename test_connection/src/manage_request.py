import requests


class ManageRequest:
    FIELDS = ("id", "name", "agentId", "runtimeEnvironmentId", "type")

    def __init__(self) -> None:
        self.session = requests.Session()

    def get_all_id(self, server_url: str, headers) -> list[dict]:
        resp = self.session.get(
            f"{server_url}/api/v2/connection", headers=headers, timeout=10
        )
        resp.raise_for_status()
        r = resp.json()

        if isinstance(r, dict):  # in case of a single connection
            r = [r]

        return [{k: c.get(k) for k in self.FIELDS} for c in r if not c.get("internal")]

    def get_test_ith(
        self, server_url: str, list_connections: list[dict], headers
    ) -> list[dict]:
        results = []
        for connection in list_connections:
            conn_id = connection["id"]
            url = f"{server_url}/api/v2/connection/test/{conn_id}"
            response = self.session.get(url, headers=headers, timeout=10)

            if response.status_code == 200:
                test_result = {
                    "status_code": 200,
                    "message": "Connection test successful",
                    "test_type": "success",
                }
            else:
                payload = response.json()
                test_result = {
                    "status_code": payload["statusCode"],
                    "message": payload["description"],
                    "test_type": payload["@type"],
                }

            results.append({**connection, **test_result})

        return results
