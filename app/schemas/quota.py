from pydantic import BaseModel, ConfigDict


class QuotaOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    animal_type: str
    current: int
    total: int