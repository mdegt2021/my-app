from fastapi import APIRouter, HTTPException
from app.schemas.item import Item, ItemCreate

router = APIRouter(prefix="/items", tags=["items"])

_db: dict[int, Item] = {}
_next_id = 1


@router.get("/", response_model=list[Item])
def list_items():
    return list(_db.values())


@router.get("/{item_id}", response_model=Item)
def get_item(item_id: int):
    if item_id not in _db:
        raise HTTPException(status_code=404, detail="Item not found")
    return _db[item_id]


@router.post("/", response_model=Item, status_code=201)
def create_item(payload: ItemCreate):
    global _next_id
    item = Item(id=_next_id, **payload.model_dump())
    _db[_next_id] = item
    _next_id += 1
    return item


@router.put("/{item_id}", response_model=Item)
def update_item(item_id: int, payload: ItemCreate):
    if item_id not in _db:
        raise HTTPException(status_code=404, detail="Item not found")
    item = Item(id=item_id, **payload.model_dump())
    _db[item_id] = item
    return item


@router.delete("/{item_id}", status_code=204)
def delete_item(item_id: int):
    if item_id not in _db:
        raise HTTPException(status_code=404, detail="Item not found")
    del _db[item_id]
