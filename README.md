# Company Policy RAG Assistant

An AI-powered Retrieval-Augmented Generation (RAG) assistant that answers employee questions using company policy documents.

## Features

- Loads company policy documents from the knowledge base.
- Splits documents into smaller text chunks.
- Generates embeddings using FastEmbed.
- Uses FAISS for semantic search and retrieval.
- Uses Groq LLM for answer generation.
- Provides citations referencing the source policy documents.
- Refuses to answer questions when the policies do not contain the required information.
- Exposes a REST API using FastAPI.

## Technologies Used

- Python
- FastAPI
- FastEmbed
- FAISS
- Groq API
- Uvicorn

## Project Structure

```text
Company_Policy_RAG/
├── app/
├── evaluation/
│   ├── evaluate.py
│   └── results.csv
├── Knowledge_Base/
├── .env.example
├── .gitignore
├── API_CONTRACT.md
├── requirements.txt
└── README.md
```

## Setup and Installation

1. Clone the repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   cd Company_Policy_RAG
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file and add your Groq API key:

   ```text
   GROQ_API_KEY=your_groq_api_key_here
   ```

## Running the Application

Start the API server:

```bash
uvicorn app.main:app --reload
```

The application runs at:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks API health |
| POST | `/ask` | Accepts employee policy questions and returns answers with citations |

Example request:

```json
{
  "question": "How many days of annual leave do I get?"
}
```

## Evaluation

The evaluation script tests the assistant against 15 questions.

Run it while the API server is running:

```bash
python evaluation/evaluate.py
```

Results are saved to `evaluation/results.csv`.

## Limitations

The assistant can only answer questions supported by the policy documents in its knowledge base. It returns a refusal when the required information is unavailable.

