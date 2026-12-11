
import httpx

from app.core.config import get_settings


async def send_text_message(
    recipient_id: str,
    text: str
) -> None:

    settings = get_settings()

    if settings.messenger_page_access_token is None:
        raise RuntimeError(
            "Messenger access token is not configured"
        )

    if not settings.messenger_page_id:
        raise RuntimeError(
            "Messenger page ID is not configured"
        )

    access_token = (
        settings.messenger_page_access_token
        .get_secret_value()
    )

    url = (
        f"https://graph.facebook.com/"
        f"{settings.messenger_api_version}/"
        f"{settings.messenger_page_id}/messages"
    )

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    payload = {
        "recipient": {
            "id": recipient_id
        },
        "messaging_type": "RESPONSE",
        "message": {
            "text": text
        }
    }

    async with httpx.AsyncClient(timeout=5.0) as client:

        response = await client.post(
            url=url,
            headers=headers,
            json=payload
        )

        response.raise_for_status()

    print("[MESSENGER] Message sent", flush=True)
