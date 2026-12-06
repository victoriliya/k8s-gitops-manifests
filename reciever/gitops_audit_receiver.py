import logging
from datetime import datetime, timezone

from fastapi import FastAPI, Request

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger("GitOpsAuditReceiver")

app = FastAPI()
audit_history = []


@app.get("/")
async def home():
    return {
        "service": "CloudScale GitOps Audit Receiver",
        "status": "running",
        "total_events_logged": len(audit_history),
        "recent_events": audit_history[-10:],
    }


@app.post("/webhook/gitops-events")
async def receive_gitops_event(request: Request):
    timestamp = datetime.now(timezone.utc).isoformat()
    payload = await request.json()

    app_name = payload.get("app", "unknown-app")
    event_type = payload.get("event_type", "UNKNOWN_EVENT")
    revision = payload.get("revision", "unknown-sha")
    message = payload.get("message", "")

    entry = {
        "timestamp": timestamp,
        "resource": app_name,
        "event": event_type,
        "revision": revision,
        "details": message,
    }
    audit_history.append(entry)

    logger.warning(
        f"AUDIT LOG | Timestamp: {timestamp} | Resource: {app_name} | "
        f"Event: {event_type} | Revision: {revision} | Details: {message}"
    )
    return {"status": "logged", "timestamp": timestamp}