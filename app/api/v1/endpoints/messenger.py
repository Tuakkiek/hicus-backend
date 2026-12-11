import hashlib
import hmac
import json
import httpx

from fastapi import APIRouter, Query, HTTPException, Request
from fastapi.responses import PlainTextResponse

from app.core.config import get_settings

from app.integrations.messenger.client import send_text_message


router = APIRouter(
    prefix="/webhooks/messenger",
    tags=["Messenger"]
)


# ==========================================
# GET Webhook - Verification
# ==========================================

@router.get("")
def verify_webhook(
    mode: str = Query(alias="hub.mode"),
    token: str = Query(alias="hub.verify_token"),
    challenge: str = Query(alias="hub.challenge")
):
    settings = get_settings()

    if settings.messenger_verify_token is None:
        raise HTTPException(
            status_code=503,
            detail="Messenger is not configured"
        )

    expected_token = (
        settings.messenger_verify_token.get_secret_value()
    )

    if mode == "subscribe" and token == expected_token:
        return PlainTextResponse(
            content=challenge,
            status_code=200
        )

    raise HTTPException(
        status_code=403,
        detail="Webhook verification failed"
    )


# ==========================================
# HMAC-SHA256 Signature Verification
# ==========================================

def verify_signature(
    payload: bytes,
    signature: str,
    app_secret: str
) -> bool:

    expected_signature = hmac.new(
        key=app_secret.encode("utf-8"),
        msg=payload,
        digestmod=hashlib.sha256
    ).hexdigest()

    expected_signature = "sha256=" + expected_signature

    return hmac.compare_digest(
        expected_signature.encode("utf-8"),
        signature.encode("utf-8")
    )


# ==========================================
# POST Webhook - Receive Events
# ==========================================

@router.post("")
async def receive_webhook(request: Request):

    print("[MESSENGER] Webhook received", flush=True)

    settings = get_settings()

    if settings.messenger_app_secret is None:

        print("[MESSENGER] App Secret missing", flush=True)

        raise HTTPException(
            status_code=503,
            detail="Messenger is not configured"
        )

    print("[MESSENGER] App Secret configured", flush=True)

    payload = await request.body()

    print("[MESSENGER] Payload size:", len(payload), flush=True)

    signature = request.headers.get("X-Hub-Signature-256")

    if signature is None:

        print("[MESSENGER] Signature header missing", flush=True)

        raise HTTPException(
            status_code=403,
            detail="Missing webhook signature"
        )

    print("[MESSENGER] Signature header found", flush=True)

    app_secret = (
        settings.messenger_app_secret.get_secret_value()
    )

    if not verify_signature(
        payload,
        signature,
        app_secret
    ):

        print("[MESSENGER] Signature invalid", flush=True)

        raise HTTPException(
            status_code=403,
            detail="Invalid webhook signature"
        )

    print("[MESSENGER] Signature verified", flush=True)

    try:
        data = json.loads(payload)

    except (json.JSONDecodeError, UnicodeDecodeError):
        raise HTTPException(
            status_code=400,
            detail="Invalid JSON payload"
        )

    if not isinstance(data, dict) or data.get("object") != "page":
        raise HTTPException(
            status_code=400,
            detail="Unsupported webhook object"
        )

    for entry in data.get("entry", []):

        page_id = entry.get("id")

        print(
            "[MESSENGER] Received Page ID:",
            page_id,
            flush=True
        )

        print(
            "[MESSENGER] Expected Page ID:",
            settings.messenger_page_id,
            flush=True
        )

        if page_id != settings.messenger_page_id:

            print("[MESSENGER] Page ID mismatch", flush=True)

            continue

        for event in entry.get("messaging", []):

            sender_id = event.get("sender", {}).get("id")

            message = event.get("message")

            if not message:
                continue

            if message.get("is_echo"):
                continue

            message_id = message.get("mid")

            text = message.get("text")
            
            if not isinstance(text, str) or not text:
                continue
            
            if not isinstance(sender_id, str) or not sender_id:
                continue
            
            print("[MESSENGER] Received text message", flush=True)
            print("[MESSENGER] Message length:", len(text), flush=True)
            
            reply = f"Hicus đã nhận được tin nhắn: {text[:500]}"
            
            try:
                await send_text_message(
                    recipient_id=sender_id,
                    text=reply
                )
            
            except httpx.HTTPStatusError as exc:
            
                print(
                    "[MESSENGER] Send API HTTP error:",
                    exc.response.status_code,
                    flush=True
                )
            
            except httpx.RequestError:
            
                print(
                    "[MESSENGER] Network error",
                    flush=True
                )
            
            except RuntimeError:
            
                print(
                    "[MESSENGER] Configuration error",
                    flush=True
                )

    return {"status": "received"}
