from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message":"Hello World"}


@app.get("/items/")

def read_items():
    return{"items":["items1" ,"item2" ,"item3"]}


@app.put("/items/{item_id}")
def update_item(item_id:int,name:str,price:float):
    return {"items_id":item_id,"items_name":name,"items_price":price}

@app.post("/items/")
def create_item(name:str,price:float):
    return {"item_name":name,"items_price":price}
@app.delete("/items/{{items_id}")
def delete_item(item_id:int):
    return {"message":f"Item{item_id} delete"}