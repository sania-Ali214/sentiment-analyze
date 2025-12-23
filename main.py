from fastapi import FastAPI
from pydantic import BaseModel
from textblob import TextBlob
import datetime

app = FastAPI(
    title="Easy Sentiment Analyzer API",
    description="Fast & Lightweight Sentiment Prediction",
    version="1.0"
)

class TextInput(BaseModel):
    text: str

@app.get("/")
def home():
    return {
        "message": "API is running successfully",
        "time": str(datetime.datetime.now())
    }

@app.post("/predict")
def predict(data: TextInput):

    blob = TextBlob(data.text)
    polarity = blob.sentiment.polarity

    if polarity > 0:
        sentiment = "POSITIVE"
    elif polarity < 0:
        sentiment = "NEGATIVE"
    else:
        sentiment = "NEUTRAL"

    return {
        "input_text": data.text,
        "sentiment": sentiment,
        "polarity_score": round(polarity, 3)
    }
