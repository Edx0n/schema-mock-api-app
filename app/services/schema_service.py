from app.store import db
from app.schemas.models import MockSchema, MockSchemaCreate
import uuid

class SchemaService:
    def get_all(self): return list(db.values())
    def get_by_id(self, id: str): return db.get(id)
    def create(self, data: MockSchemaCreate):
        id = str(uuid.uuid4())
        new_item = MockSchema(id=id, **data.model_dump())
        db[id] = new_item
        return new_item
    def update(self, id: str, data: MockSchemaCreate):
        if id not in db: return None
        updated = MockSchema(id=id, **data.model_dump())
        db[id] = updated
        return updated
    def delete(self, id: str):
        return db.pop(id, None) is not None