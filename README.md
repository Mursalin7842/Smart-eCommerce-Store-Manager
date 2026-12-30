# Smart eCommerce Store Manager

A local product search engine and AI store assistant that answers shoppers’ questions using only the store’s own product data.

Built for Phase 5 (AI Master Phase) of the BSS SWE Internship Program.

## Status

- [x] Environment setup and Gemini API key test
- [x] Product and sales datasets
- [ ] Module A: product search and similar items
- [ ] Module B: store assistant chatbot
- [ ] Module C: FastAPI service
- [ ] Module D: store dashboard
- [ ] Stock-out alert (bonus)
- [ ] Test report

## Features (in development)

- **Search:** describe a product and get ranked matches (TF-IDF and cosine similarity, runs locally).
- **Similar items:** “You may also like” suggestions for any product.
- **Store assistant:** answers price and stock questions from `products.csv` using Gemini.
- **Dashboard:** stock KPIs, product search and a chat panel.

## Tech stack

Python, FastAPI, pandas, scikit-learn, Google Gemini API, HTML, Bootstrap 5, vanilla JavaScript.

## Project structure

```
bss-ecommerce-ai-manager/
├── data/            products.csv, sales.csv
├── scripts/         explore_data.py
├── backend/         main.py, schemas.py, recommender.py, chatbot.py
├── frontend/        index.html, style.css, app.js
├── eval/            chat_questions.csv
├── docs/            test-report.md, data-prompts.md
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

You need Python 3.10 or newer, Git, and a free [Gemini API key](https://aistudio.google.com/app/apikey).

```bash
git clone https://github.com/Mursalin7842/bss-ecommerce-ai-manager.git
cd bss-ecommerce-ai-manager
python -m venv venv
```

Activate the virtual environment:

```bash
# Windows PowerShell
.\venv\Scripts\Activate.ps1

# macOS or Linux
source venv/bin/activate
```

Install the dependencies and create your `.env` file:

```bash
pip install -r requirements.txt
cp .env.example .env
```

Open `.env` and add your key:

```
GEMINI_API_KEY=your_key_here
```

Never commit `.env`.

## Run

Check the data:

```bash
python scripts/explore_data.py
```

Start the API from the project root (available once Module C is complete):

```bash
uvicorn backend.main:app --reload
```

API documentation: http://127.0.0.1:8000/docs

In a second terminal, start the dashboard (available once Module D is complete):

```bash
python -m http.server 5500 --directory frontend
```

Then open http://127.0.0.1:5500

## API endpoints (planned)

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Service, data and AI configuration status |
| GET | `/api/products` | List products, with optional `category` and `q` |
| POST | `/api/recommend` | Search by text, or find similar items by product ID |
| POST | `/api/chat` | Ask the store assistant |
| GET | `/api/stock-alerts` | Products at risk of running out (bonus) |

## Data

All data is fictional and was generated with an AI chat tool. The prompts are saved in `docs/data-prompts.md`.

- `data/products.csv`: 50 products in 6 categories. Columns: `product_id`, `name`, `category`, `price` (BDT), `stock_qty`, `color`, `tags`, `description`.
- `data/sales.csv`: daily units sold per product, 30 November to 29 December 2026. Columns: `date`, `product_id`, `units_sold`.

## Author

Mursaline Huqe