from fastapi import APIRouter
from app.dashboard import get_dashboard_html
from app.storage.repository import Repository

router = APIRouter()
repo = Repository()


@router.get("/")
def home():
    return {"message": "SOC Threat Monitoring API is running"}


@router.get("/dashboard")
def dashboard():
    return get_dashboard_html()


@router.get("/events")
def get_events():
    return repo.get_all_events()


@router.get("/alerts")
def get_alerts():
    return repo.get_all_alerts()