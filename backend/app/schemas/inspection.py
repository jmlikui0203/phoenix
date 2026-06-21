from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


InspectionResult = Literal["pass", "fail", "rework"]


class InspectionBase(BaseModel):
    order_no: str = Field(..., examples=["SO-2026-0001"])
    style_no: str = Field(..., examples=["RUN-1188"])
    production_line: str = Field(..., examples=["A1"])
    inspector: str = Field(..., examples=["Zhang Wei"])
    inspected_at: date
    sample_size: int = Field(..., ge=1)
    defect_count: int = Field(..., ge=0)
    result: InspectionResult
    notes: str | None = None


class InspectionCreate(InspectionBase):
    pass


class InspectionRead(InspectionBase):
    id: int
