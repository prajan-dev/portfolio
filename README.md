# My Portfolio Website #
This portfolio showcases my hands-on projects, skills in Python, React, PostgreSQL, LLMs, RAG, and vector databases, along with my certifications.

## Live Links

- [View my portfolio](https://prajan-dev.github.io/portfolio/)
- [Backend API documentation](https://portfolio-8n1g.onrender.com/docs)


## Deployment

### Frontend — GitHub Pages

- Published folder: `frontend/`
- Workflow: `.github/workflows/deploy.yml`
- Runs automatically when changes are pushed to `main`.
- Can also be started manually using Run workflow.

### Backend — Render

| Setting | Value |
|---|---|
| Service type | Web Service |
| Language | Python 3 |
| Python version | 3.13.12, specified in `.python-version` |
| Branch | `main` |
| Root Directory | Leave blank |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `python -m uvicorn backend.main:app --host 0.0.0.0 --port $PORT` |
| Compute | Free |

### Environment Variables

Configure these in Render:

- `OPENAI_API_KEY`: your OpenAI API key, stored privately.
- `FRONTEND_ORIGIN`: `https://prajan-dev.github.io`

The backend restores an empty Chroma collection from
`backend/data/portfolio_index.json` without generating new embeddings.

Render Free may sleep during inactivity, delaying the next response.
OpenAI API usage is billed separately.

## Local Setup — Windows Command Prompt

Requires Git and Python 3.13.

### Backend

Clone the repository and create a virtual environment:

```bat
git clone https://github.com/prajan-dev/portfolio.git
cd portfolio
py -3.13 -m venv .venv313
.venv313\Scripts\activate
python -m pip install -r requirements.txt
copy .env.example .env
```

Edit `.env` and set:

```dotenv
OPENAI_API_KEY=your_api_key_here
FRONTEND_ORIGIN=http://127.0.0.1:5500
```

Replace `your_api_key_here` with your own key.
Keep `.env` excluded from Git.

Start the backend from the repository root:

```bat
python -m uvicorn backend.main:app --reload
```

- Health check: http://127.0.0.1:8000/health
- API documentation: http://127.0.0.1:8000/docs

### Frontend

Keep the backend running. Open a second terminal in the repository root.

To test against your local backend, temporarily change the fetch URL
in `frontend/portfolio.js` to:

```text
http://127.0.0.1:8000/ask
```

Start a local frontend server:

```bat
python -m http.server 5500 --bind 127.0.0.1 --directory frontend
```

Open http://127.0.0.1:5500 in your browser.

Before publishing, restore the hosted API URL in `frontend/portfolio.js`:

```text
https://portfolio-8n1g.onrender.com/ask
```