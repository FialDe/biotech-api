from fastapi import FastAPI
from pydantic import BaseModel

MAX_LEN = 1000

# Maak app
app = FastAPI()

# Input structuur
class SequenceInput(BaseModel):
    sequence: str

# Dummy model (tijdelijk!)
def predict_structure(seq):
    coords = []
    for i in range(len(seq)):
        coords.append([i * 1.0, i * 0.5, i * 0.2])
    return coords

# Endpoint
@app.post("/predict")
def predict(data: SequenceInput):
    seq = data.sequence.upper()

    if not all(c in "AUGC" for c in seq):
        return {"error": "Sequence must contain only A, U, G, C"}
    
    if len(seq) == 0:
        return {"error": "Sequence cannot be empty"}
     
    if len(seq) > MAX_LEN:
        return {"error": f"Sequence is too long (max {MAX_LEN} nucleotides)"}

    coords = predict_structure(seq)

    return {
        "length": len(seq),
        "coords": coords
    }