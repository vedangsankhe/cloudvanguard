from pydantic import BaseModel, ConfigDict
from typing import Literal
from pydantic import Field

class AdviceOut(BaseModel):
    recommendation: Literal["STOP", "DOWNSIZE", "REVIEW", "KEEP"]
    explanation: str = Field(min_length=10, max_length=600)
    confidence: Literal["LOW", "MEDIUM", "HIGH"]


class ResourceOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    resource_id: str
    name: str
    resource_type: str
    region: str
    monthly_cost_usd: float
    cpu_utilization: float
    idle_days: int
    status: str

class ResourceAnalysis(ResourceOut):
    is_wasteful: bool
    severity: str
    reasons: list[str]
    estimated_monthly_saving: float