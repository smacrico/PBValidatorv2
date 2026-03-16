from msal import ConfidentialClientApplication

def get_token(cfg):

    tenant=cfg["powerbi"]["tenant_id"]

    client=cfg["powerbi"]["client_id"]

    secret=cfg["powerbi"]["client_secret"]

    authority=f"https://login.microsoftonline.com/{tenant}"

    scope=["https://analysis.windows.net/powerbi/api/.default"]

    app=ConfidentialClientApplication(
        client,
        authority=authority,
        client_credential=secret
    )

    token=app.acquire_token_for_client(scopes=scope)

    return token["access_token"]