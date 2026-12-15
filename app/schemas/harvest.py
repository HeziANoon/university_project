from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


class HarvestEventOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    hunter_fio: str
    animal: str
    district: Optional[str] = None
    timestamp: datetime
    weight_kg: Optional[int] = None
    image_url: Optional[str] = None
    status: str