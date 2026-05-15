from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import math

app = FastAPI()

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Serve the calculator UI
@app.get("/")
async def read_root():
    return FileResponse("static/index.html")

# Define the request model
class CalcRequest(BaseModel):
    expression: str

# Calculator endpoint
@app.post("/api/calc")
async def calculate(request: CalcRequest):
    try:
        # Safely evaluate the expression (basic arithmetic only)
        # For security, in production use a proper expression parser
        result = eval(request.expression, {"__builtins__": None}, {
            "math": math,
            "sqrt": math.sqrt,
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "pi": math.pi,
            "e": math.e
        })
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid expression: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 
