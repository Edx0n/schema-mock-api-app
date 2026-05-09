from app.schemas.models import MockSchema

db = {
    "1": MockSchema(id="1", name="User Profile", definition={"type": "object", "properties": {"username": {"type": "string"}}}),
    "2": MockSchema(id="2", name="Product Catalog", definition={"type": "array", "items": {"type": "number"}})
}