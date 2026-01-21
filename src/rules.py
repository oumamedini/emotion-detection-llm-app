from datetime import datetime, timedelta

DOWN = {"sad", "angry", "fear"}

def is_down(emotion: str, score: float, threshold: float = 0.75) -> bool:
    return (emotion or "").lower() in DOWN and float(score) >= threshold

def can_send_email(last_sent_ts: str | None, cooldown_minutes: int = 10) -> bool:
    if not last_sent_ts:
        return True
    last = datetime.fromisoformat(last_sent_ts)
    return datetime.now() - last >= timedelta(minutes=cooldown_minutes)
