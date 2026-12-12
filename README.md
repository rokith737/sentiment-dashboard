\# AI-Powered News Sentiment Dashboard



\## Project Overview



An AI-powered sentiment analysis application that

classifies news articles into Positive, Negative,

and Neutral categories using a pretrained DistilBERT

model. The application combines a FastAPI backend

with a React.js frontend to provide an interactive

sentiment analysis experience.



\## Key Features



\- AI-powered sentiment classification

\- Multiple article analysis

\- Positive, Negative and Neutral sentiment categories

\- Sentiment confidence scores

\- Interactive React.js dashboard

\- REST API integration

\- Docker-based containerization

\- Model performance evaluation



\## Technology Stack



| Component | Technology |

|-----------|------------|

| Programming | Python, JavaScript |

| Frontend | React.js, Vite |

| Backend | FastAPI, Uvicorn |

| AI Model | DistilBERT |

| ML Framework | PyTorch |

| NLP | Hugging Face Transformers |

| Containerization | Docker, Docker Compose |

| Version Control | Git, GitHub |



\## System Architecture



User Input

&#x20;   ↓

React.js Frontend

&#x20;   ↓

FastAPI Backend

&#x20;   ↓

DistilBERT Sentiment Model

&#x20;   ↓

Sentiment Classification

&#x20;   ↓

Dashboard Results



\## Project Structure



```text

sentiment-dashboard/

├── backend/

│   ├── main.py

│   ├── eval.py

│   ├── eval\_data.csv

│   ├── requirements.txt

│   └── Dockerfile

├── frontend/

│   ├── src/

│   ├── index.html

│   ├── package.json

│   ├── vite.config.js

│   └── Dockerfile

├── docker-compose.yml

├── .gitignore

└── README.md

```



\## Installation and Execution



\### Clone the Repository



```bash

git clone https://github.com/rokith737/sentiment-dashboard.git

cd sentiment-dashboard

```



\### Method 1: Using Docker



```bash

docker compose up --build

```



\### Method 2: Manual Installation



Backend:



```bash

cd backend

pip install -r requirements.txt

uvicorn main:app --port 8001 --reload

```



Frontend (in a separate terminal):



```bash

cd frontend

npm install

npm run dev -- --port 5174

```



\## Application URLs



\- Frontend: http://localhost:5174

\- Backend: http://localhost:8001

\- API Documentation: http://localhost:8001/docs



\## API Endpoints



| Method | Endpoint | Description |

|--------|----------|-------------|

| GET | /health | Check backend status |

| POST | /analyze | Analyze article sentiments |



\## Model Evaluation



The project includes an evaluation script to measure

classification performance using accuracy, precision,

recall and F1-score on labelled binary sentiment data.



```bash

cd backend

python eval.py

```



\## Sentiment Classification



The application uses a pretrained DistilBERT model

for positive and negative sentiment classification.

Predictions with confidence below 80% are displayed

as Neutral.



\## Future Enhancements



\- Real-time news API integration

\- Database integration

\- Multilingual sentiment analysis

\- Advanced text summarization

\- Cloud deployment



\## Author



Rokith S



B.Tech Computer Science and Engineering

(Artificial Intelligence and Machine Learning)



GitHub: https://github.com/rokith737

