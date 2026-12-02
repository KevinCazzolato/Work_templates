# prima cosa: fare login su azure, poi su IDMC ed ottenere la session id come fine
import requests
import yaml
from pathlib import Path

BASE_PATH_AZ = "https://login.microsoftonline.com"
BASE_PATH_INFO = "https://dm1-em.informaticacloud.com"
CONFIG_PATH = Path(__file__).resolve().parent.parent / "data" / "credential.yaml"


def _check(r):
    try:
        r.raise_for_status()
    except requests.HTTPError as e:
        raise RuntimeError(f"{e}\nRisposta del server: {r.text}") from e


def login_azure(client_id, azure_tenant_id, client_secret, username, password, scope):
    path = f"{BASE_PATH_AZ}/{azure_tenant_id}/oauth2/v2.0/token"
    dic = {
        "client_id": client_id,
        "client_secret": client_secret,
        "username": username,
        "password": password,
        "scope": scope,
        "grant_type": "password",
    }
    headers = {"Accept": "application/json"}
    r = requests.post(path, data=dic, headers=headers, timeout=30)
    _check(r)
    r = r.json()
    token = r["access_token"]
    return token


def Login_IDMC(token, org_id):
    headers = {"Accept": "application/json"}
    dic = {
        "oauthToken": token,
        "orgID": org_id,
    }
    path = f"{BASE_PATH_INFO}/ma/api/v2/user/loginOAuth"
    r = requests.post(path, data=dic, headers=headers, timeout=30)
    _check(r)
    r = r.json()
    session_id = r["icSessionId"]
    return session_id


def get_session():
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    info_credential = config["informatica"]
    auth_credential = config["auth"]
    azure_credential = config["azure"]
    token = login_azure(
        client_id=azure_credential["client_id"],
        azure_tenant_id=azure_credential["tenant_id"],
        client_secret=azure_credential["client_secret"],
        username=auth_credential["username"],
        password=auth_credential["password"],
        scope=azure_credential["scope"],
    )
    session_id = Login_IDMC(token=token, org_id=info_credential["org_id"])
    return session_id


if __name__ == "__main__":
    session_id = get_session()
    print("Login OK, session id:", session_id)
