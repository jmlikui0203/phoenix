from datetime import date

from fastapi import APIRouter

from app.schemas.inspection import InspectionCreate, InspectionRead

router = APIRouter()


SAMPLE_INSPECTIONS: list[InspectionRead] = [
    InspectionRead(
        id=1,
        order_no="SO-2026-0001",
        style_no="RUN-1188",
        production_line="A1",
        inspector="Zhang Wei",
        inspected_at=date.today(),
        sample_size=80,
        defect_count=3,
        result="pass",
        notes="首件确认通过，针车线迹稳定。",
    )
]


@router.get("", response_model=list[InspectionRead])
def list_inspections() -> list[InspectionRead]:
    return SAMPLE_INSPECTIONS


@router.post("", response_model=InspectionRead, status_code=201)
def create_inspection(payload: InspectionCreate) -> InspectionRead:
    record = InspectionRead(id=len(SAMPLE_INSPECTIONS) + 1, **payload.model_dump())
    SAMPLE_INSPECTIONS.append(record)
    return record
