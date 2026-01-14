from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from models import Item, ItemUpdate, ItemResponse
from database import db
from ai_service import ai_service
from bson import ObjectId

app = FastAPI(title="AI CRUD API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/items", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_item(item: Item):
    sentiment_analysis = ai_service.analyze_sentiment(item.content)
    
    item_data = item.dict()
    item_data["sentiment"] = sentiment_analysis.get("sentiment", "NEUTRAL")
    item_data["confidence"] = sentiment_analysis.get("confidence", 0)
    
    item_id = db.create(item_data)
    return {"id": item_id, "message": "Item created successfully"}

@app.get("/items/{item_id}", response_model=dict)
def read_item(item_id: str):
    try:
        item = db.read_one(item_id)
        if not item:
            raise HTTPException(status_code=404, detail="Item not found")
        
        item["id"] = str(item["_id"])
        del item["_id"]
        return item
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/items", response_model=list)
def read_all_items():
    items = db.read_all()
    for item in items:
        item["id"] = str(item["_id"])
        del item["_id"]
    return items

@app.put("/items/{item_id}", response_model=dict)
def update_item(item_id: str, item: ItemUpdate):
    try:
        update_data = item.dict(exclude_unset=True)
        
        if "content" in update_data:
            sentiment = ai_service.analyze_sentiment(update_data["content"])
            update_data["sentiment"] = sentiment.get("sentiment", "NEUTRAL")
            update_data["confidence"] = sentiment.get("confidence", 0)
        
        modified_count = db.update(item_id, update_data)
        
        if modified_count == 0:
            raise HTTPException(status_code=404, detail="Item not found")
        
        return {"message": "Item updated successfully", "modified": modified_count}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: str):
    try:
        deleted_count = db.delete(item_id)
        if deleted_count == 0:
            raise HTTPException(status_code=404, detail="Item not found")
        return None
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "OK", "service": "AI CRUD API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
