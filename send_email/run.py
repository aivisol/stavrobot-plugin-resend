#!/usr/bin/env -S uv run
# /// script
# dependencies = ["requests"]
# ///

import json
import sys
from pathlib import Path


def main() -> None:
    config = json.loads(Path("../config.json").read_text())
    api_key = config["api_key"]
    from_email = config["from_email"]

    params = json.load(sys.stdin)

    to = params["to"]
    subject = params["subject"]
    body = params["body"]

    payload = {
        "from": from_email,
        "to": [addr.strip() for addr in to.split(",")],
        "subject": subject,
        "text": body,
    }

    if cc := params.get("cc"):
        payload["cc"] = [addr.strip() for addr in cc.split(",")]

    if reply_to := params.get("reply_to"):
        payload["reply_to"] = [reply_to]

    import requests

    response = requests.post(
        "https://api.resend.com/emails",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json=payload,
    )

    if not response.ok:
        error = response.json() if response.content else {"message": response.reason}
        print(json.dumps({"error": error.get("message", str(error))}), file=sys.stderr)
        sys.exit(1)

    data = response.json()
    json.dump({"id": data["id"], "status": "sent"}, sys.stdout)


main()
