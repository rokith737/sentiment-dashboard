from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from transformers import pipeline

app = FastAPI(title="LLM-Powered News Sentiment Dashboard")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# DistilBERT fine-tuned for sentiment (binary POSITIVE/NEGATIVE), loaded once.
clf = pipeline("text-classification",
               model="distilbert-base-uncased-finetuned-sst-2-english", top_k=None)
NEUTRAL_THRESHOLD = 0.80  # model is binary: low-confidence predictions are reported as NEUTRAL

class Articles(BaseModel):
    articles: list[str] = Field(min_length=1)

def label_of(text: str):
    scores = {d["label"]: d["score"] for d in clf(text, truncation=True, max_length=512)[0]}
    label, conf = max(scores.items(), key=lambda kv: kv[1])
    if conf < NEUTRAL_THRESHOLD:
        label = "NEUTRAL"
    return label, round(conf, 4)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze")
def analyze(req: Articles):
    items, counts = [], {"POSITIVE": 0, "NEGATIVE": 0, "NEUTRAL": 0}
    for text in req.articles:
        label, conf = label_of(text)
        counts[label] += 1
        items.append({"text": text, "sentiment": label, "confidence": conf})
    return {"total": len(items), "counts": counts, "items": items}
