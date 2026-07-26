# ?? URL Shortener

A full-stack URL shortener built with **FastAPI** (Python) and **SQLite**, with click analytics and a simple web frontend.

## Features

- Shorten any long URL into a random 6-character code
- Redirects visitors from the short link to the original URL
- Tracks every click with a timestamp
- View total click count for any short link via a stats endpoint
- Simple web interface — no need for API tools to use it

## Tech Stack

- **Backend:** Python, FastAPI
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript (vanilla, no framework)

## How It Works

1. Paste a long URL into the input box on the homepage
2. Click "Shorten" — the backend generates a random code and saves the code ? URL pair in a database
3. Visiting `/go/{code}` looks up the original URL and redirects you there, while logging the click
4. Visiting `/stats/{code}` shows how many times that link has been clicked

## Running It Locally

```bash
git clone https://github.com/vanshika-sys440/url-shortener-.git
cd url-shortener-
python -m venv venv
venv\Scripts\activate
pip install fastapi uvicorn
uvicorn main:app --reload
```

Then open `http://127.0.0.1:8000` in your browser.

## What I Learned Building This

This was my first full-stack project — built from scratch while learning FastAPI, SQLite, and how a backend and frontend actually talk to each other over HTTP. Along the way I also learned real-world debugging: checking whether files are actually saved to disk, killing stuck background processes, and reading server logs to trace bugs.

## Possible Future Additions

- Custom short codes (user-chosen instead of random)
- A dashboard showing all links created
- Charts for click activity over time
- User accounts, so links are tied to a specific person
