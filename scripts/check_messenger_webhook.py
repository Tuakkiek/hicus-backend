
import hashlib
import hmac
import json

import httpx

from app.core.config import get_settings


def main():

    settings = get_settings()

    if settings.messenger_app_secret is None:
        raise RuntimeError("App Secret is not configured")

    app_secret = (
        settings.messenger_app_secret.get_secret_value()
    )

    data = {
        "object": "page",
        "entry": [
            {
                "id": settings.messenger_page_id,
                "messaging": [
                    {
                        "sender": {
                            "id": "123456789"
                        },
                        "recipient": {
                            "id": settings.messenger_page_id
                        },
                        "message": {
                            "mid": "m_demo_001",
                            "text": "Hello Hicus!"
                        }
                    }
                ]
            }
        ]
    }

    payload = json.dumps(data).encode("utf-8")

    signature = hmac.new(
        key=app_secret.encode("utf-8"),
        msg=payload,
        digestmod=hashlib.sha256
    ).hexdigest()

    headers = {
        "Content-Type": "application/json",
        "X-Hub-Signature-256": f"sha256={signature}"
    }

    response = httpx.post(
        url="https://hicus-backend.onrender.com/api/v1/webhooks/messenger",
        content=payload,
        headers=headers,
        timeout=120
    )

    print("Status code:", response.status_code)
    print("Response:", response.text)


if __name__ == "__main__":
    main()
