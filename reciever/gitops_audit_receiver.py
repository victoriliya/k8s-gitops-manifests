import logging
from datetime import datetime, timezone
from fastapi import FastAPI, Request

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
logger = logging.getLogger("GitOpsAuditReceiver")

app = FastAPI()

@app.post("/webhook/gitops-events")
async def receive_gitops_event(request: Request):
    timestamp = datetime.now(timezone.utc).isoformat()
    payload = await request.json()

    app_name = payload.get("app", "unknown-app")
    event_type = payload.get("event_type", "UNKNOWN_EVENT")
    revision = payload.get("revision", "unknown-sha")
    message = payload.get("message", "")

    logger.warning(
        f"AUDIT LOG | Timestamp: {timestamp} | Resource: {app_name} | "
        f"Event: {event_type} | Revision: {revision} | Details: {message}"
    )
    return {"status": "logged", "timestamp": timestamp}
