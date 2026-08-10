"""
Analytics endpoints - CSV import, metrics, summary, insights
"""

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas.analytics import (
    AnalyticsMetricsResponse,
    AnalyticsSummaryResponse,
    InsightsGenerateRequest,
    InsightsGenerateResponse,
)
from app.services.analytics_service import AnalyticsService

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.post("/import/csv")
async def import_analytics_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Импортировать аналитику из CSV файла"""
    service = AnalyticsService(db)
    try:
        content = await file.read()
        result = service.import_csv(content.decode("utf-8"))
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/metrics", response_model=List[AnalyticsMetricsResponse])
async def get_metrics(db: Session = Depends(get_db)):
    """Получить все метрики аналитики"""
    service = AnalyticsService(db)
    return service.get_all_metrics()


@router.get("/summary", response_model=AnalyticsSummaryResponse)
async def get_summary(db: Session = Depends(get_db)):
    """Получить сводную аналитику"""
    service = AnalyticsService(db)
    return service.get_summary()


@router.post("/insights/generate", response_model=InsightsGenerateResponse)
async def generate_insights(
    request: InsightsGenerateRequest,
    db: Session = Depends(get_db)
):
    """Сгенерировать инсайты на основе аналитики"""
    service = AnalyticsService(db)
    try:
        result = service.generate_insights(request)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
