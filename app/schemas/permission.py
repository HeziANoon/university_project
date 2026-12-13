from pydantic import BaseModel, ConfigDict


class PermissionCreate(BaseModel):
    hunter_fio: str
    animal_type: str


class PermissionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    number: str
    fio: str
    date: str
    animal: str
    status: str