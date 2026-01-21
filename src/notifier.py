import requests

def notify_n8n(webhook_url: str, payload: dict) -> bool:
    try:
        r = requests.post(webhook_url, json=payload, timeout=10)
        return 200 <= r.status_code < 300
    except Exception:
        return False
