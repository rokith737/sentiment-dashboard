# LLM-Powered News Sentiment Dashboard
Python · FastAPI · DistilBERT · Hugging Face · React.js

## Run (Docker)
    docker compose up --build        # UI: http://localhost:5174   API docs: http://localhost:8001/docs
## Run (manual)
    cd backend && pip install -r requirements.txt && uvicorn main:app --port 8001 --reload
    cd frontend && npm install && npm run dev
## Evaluate
    cd backend && python eval.py      # replace eval_data.csv with your labelled set
## Notes
The checkpoint is binary (POSITIVE/NEGATIVE); predictions under 0.80 confidence are shown as NEUTRAL (NEUTRAL_THRESHOLD in main.py).
