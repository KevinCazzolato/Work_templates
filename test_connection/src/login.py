# prima cosa: fare login su azure, poi su IDMC ed ottenere la session id come fine
import requests
import yaml

BASE_PATH = "https://login.microsoftonline.com"


def login_azure(client_id, azure_tenant_id, client_secret, username, password, scope):
    path = f"{BASE_PATH}/{azure_tenant_id}/oauth2/v2.0/token"
    dic = {
        "client_id": client_id,
        "client_secret": client_secret,
        "username": username,
        "password": password,
        "scope": scope,
        "grant_type": "password",
    }
    requests.post(path, data=dic)


if __name__ == "__main__":

    with open("credential.yaml", "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
