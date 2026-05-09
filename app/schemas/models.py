from pydantic import BaseModel, Field
from typing import Dict, Any, Optional

class MockSchemaCreate(BaseModel):
    name: str = Field(..., min_length=1)
    definition: Dict[str, Any]

class MockSchema(MockSchemaCreate):
    id: str