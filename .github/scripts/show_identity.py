# ABOUTME: Prints the identity claims GitHub puts in this job's OIDC token; never prints the token.
# ABOUTME: A cloud role trusts exactly these values; needs id-token: write.
import base64
import json
import os
import urllib.request

SHOWN = ("iss", "aud", "sub", "environment", "ref", "job_workflow_ref", "repository_id", "repository_owner_id")


def claims_of(token: str) -> dict[str, object]:
    payload = token.split(".")[1]
    return json.loads(base64.urlsafe_b64decode(payload + "=" * (-len(payload) % 4)))


def main() -> None:
    url = os.environ["ACTIONS_ID_TOKEN_REQUEST_URL"] + "&audience=sts.amazonaws.com"
    headers = {"Authorization": f"bearer {os.environ['ACTIONS_ID_TOKEN_REQUEST_TOKEN']}"}
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=10) as response:
        claims = claims_of(json.load(response)["value"])
    for name in SHOWN:
        print(f"{name}: {claims.get(name, '-')}")


if __name__ == "__main__":
    main()
