from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

## ✅ 1. Define the Pydantic model properly
class SubtractModel(BaseModel):
    a: int
    b: int

# ✅ 2. GET endpoint for sum
@app.get("/mysum")
def sum2(a: int, b: int):
    return {"sum": a + b}

# ✅ 3. POST endpoint for subtraction
@app.post("/subtract")
def subtract_number(model: SubtractModel):
    return {"difference": model.a - model.b}
