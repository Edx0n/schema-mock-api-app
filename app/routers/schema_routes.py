from fastapi import APIRouter, HTTPException, status
from typing import List
from app.schemas.models import MockSchema, MockSchemaCreate
from app.services.schema_service import SchemaService

router = APIRouter()
service = SchemaService()

@router.get("/", response_model=List[MockSchema])
def list_schemas():
    return service.get_all()

@router.post("/", response_model=MockSchema, status_code=status.HTTP_201_CREATED)
def create_schema(data: MockSchemaCreate):
    return service.create(data)

@router.get("/{id}", response_model=MockSchema)
def get_schema(id: str):
    item = service.get_by_id(id)
    if not item: raise HTTPException(status_code=404, detail="Schema not found")
    return item

@router.put("/{id}", response_model=MockSchema)
def update_schema(id: str, data: MockSchemaCreate):
    item = service.update(id, data)
    if not item: raise HTTPException(status_code=404, detail="Schema not found")
    return item

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_schema(id: str):
    if not service.delete(id): raise HTTPException(status_code=404, detail="Schema not found")
    return None