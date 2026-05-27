from fastapi import FastAPI
from transformers import pipeline
from pydantic import BaseModel


app = FastAPI()

class TextInput(BaseModel):
    text: str

classfier = pipeline(
    task='sentiment-analysis'
)
@app.get("/")
def home():
    return {"message": "FastAPI is working!"}

@app.post("/predict")
def predict(data: TextInput):
    result = classfier(data.text)
    return {
        'input_text': data.text,
        'prediction': result
    }