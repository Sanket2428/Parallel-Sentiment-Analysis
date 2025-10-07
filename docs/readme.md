# Parallel Sentiment Analysis Dashboard

**Parallel Sentiment Analysis Dashboard** is a real-time web application that displays sentiment scores of user-provided text using **parallel NLP processing**. The backend leverages **FastAPI** with **ProcessPoolExecutor** to handle multiple sentiment analysis tasks concurrently, and the frontend provides a dynamic dashboard with live updates and charts.

---

## Features

- Real-time sentiment analysis via WebSocket.
- Parallel processing using Python `ProcessPoolExecutor` for high throughput.
- Visual display of sentiment scores with **Chart.js**.
- Live message feed with compound sentiment scores.
- Supports both manual input and simulated streaming from a CSV dataset.
- Uses **NLTK's VADER** sentiment analyzer for quick and reliable results.

---

## Tech Stack

- **Backend:** FastAPI, Python, NLTK, asyncio
- **Frontend:** HTML, CSS, JavaScript, Chart.js
- **Parallelism:** Python `concurrent.futures.ProcessPoolExecutor`
- **Simulation:** WebSocket-based real-time streaming from CSV dataset

---

## Folder Structure

parallel-sentiment-dashboard/
├── backend/
│ ├── init.py
│ ├── main.py # FastAPI app entrypoint
│ ├── sentiment_worker.py # Sentiment analysis worker
│ └── simulator.py # Simulate real-time text stream
├── frontend/
│ ├── index.html
│ ├── styles.css
│ └── app.js
├── data/
│ └── sample.csv # Sample dataset (CSV with 'text' column)
├── requirements.txt
└── README.md

yaml
Copy code

---

## Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd parallel-sentiment-dashboard
Create a virtual environment

bash
Copy code
python -m venv venv
# Activate
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
Install dependencies

bash
Copy code
pip install --upgrade pip
pip install -r requirements.txt
Running the Backend
Start the FastAPI server:

bash
Copy code
uvicorn backend.main:app --reload
The backend will be accessible at http://127.0.0.1:8000.

WebSocket endpoint: ws://127.0.0.1:8000/ws.

Running the Frontend
Open frontend/index.html in your browser.

Start typing text in the input box — sentiment scores will update in real-time.

The chart will display compound sentiment scores over time.

Simulating Real-Time Data
You can simulate real-time streaming from a CSV dataset:

Place your CSV file in data/sample.csv. The CSV must have a column named text.

Run the simulator script:

bash
Copy code
python backend/simulator.py
The simulator sends text lines to the backend at random intervals (0.5–2 seconds) to mimic real-time input.

WebSocket Workflow
Frontend connects to /ws WebSocket endpoint.

Text input is sent to the backend.

Backend executes sentiment analysis in parallel using ProcessPoolExecutor.

Results are sent back to frontend with sentiment scores (neg, neu, pos, compound).

Frontend updates the live message feed and chart.

Sample Output
vbnet
Copy code
Timestamp   | Compound | Text
15:42:10    | 0.842     | I love this product! It's amazing.
15:42:12    | -0.748    | This is the worst service I have ever used.
Chart displays compound sentiment scores over time.

Dependencies
fastapi==0.115.2

uvicorn[standard]==0.30.1

nltk==3.9.1

transformers==4.30.2

torch==2.8.0

pandas==2.2.3

numpy==2.3.3

streamlit==1.38.0

tqdm==4.67.1

regex==2025.9.18

joblib==1.5.2

requests==2.32.5

pyyaml==6.0.3

click==8.3.0

h11==0.16.0

typing-extensions==4.15.0

pydantic==2.11.9

starlette==0.40.0

Notes
Ensure nltk downloads the vader_lexicon during the first run.

Frontend and backend must run concurrently for real-time updates.

Adjust WS_URL in simulator.py if your backend runs on a different host or port.

License
This project is released under the MIT License.

Enjoy analyzing sentiments in real-time with parallel NLP processing! 🚀

yaml
Copy code

---

If you want, I can also create a **more compact version** of this README suitable for GitHub with badges, demo GIF placeholder, and quick start instructions.  

Do you want me to do that?