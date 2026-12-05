from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.resource import Resource
from app.schemas.resource import ResourceAnalysis, ResourceOut
from app.services.rule_engine import evaluate

router = APIRouter(prefix="/api/v1/resources", tags=["resources"])


def to_analysis(resource: Resource) -> ResourceAnalysis:
    result = evaluate(resource)
    return ResourceAnalysis(
        **ResourceOut.model_validate(resource).model_dump(),
        is_wasteful=result.is_wasteful,
        severity=result.severity,
        reasons=result.reasons,
        estimated_monthly_saving=result.estimated_monthly_saving,
    )


@router.get("", response_model=list[ResourceAnalysis])
def list_resources(db: Session = Depends(get_db)):
    resources = db.scalars(select(Resource).order_by(Resource.id)).all()
    return [to_analysis(r) for r in resources]


@router.get("/{resource_id}", response_model=ResourceAnalysis)
def get_resource(resource_id: int, db: Session = Depends(get_db)):
    resource = db.get(Resource, resource_id)
    if resource is None:
        raise HTTPException(status_code=404, detail="Resource not found")
    return to_analysis(resource)