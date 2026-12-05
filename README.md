# Relu Data App

A small Flask web app that presents the cleaned Disney Cruise and Ingredients Network datasets from the Relu Consultancy hiring challenge.

By default the app reads the CSV files in the `data` folder. If both `SUPABASE_URL` and `SUPABASE_KEY` are set, it loads the `disney_cruises` and `ingredients_companies` tables from Supabase instead, and falls back to the CSV files if that request does not succeed.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flask --app app run
```

Open http://127.0.0.1:5000

To run with Gunicorn, which is what the hosted service uses:

```bash
gunicorn app:app --bind 0.0.0.0:8000
```

Then open http://127.0.0.1:8000

## Pages

- `/` — overview, row counts, and the five answers for each objective
- `/disney` — searchable, sortable, paginated table of cruise itineraries
- `/ingredients` — searchable, sortable, paginated table of supplier companies

Each table page also has a button to download the cleaned CSV.

## Deploy on Render

Render deploys this app from a Git repository. A zip of the project is useful for backup or for uploading the files into a new repo, but Render needs the project in GitHub, GitLab, or Bitbucket.

1. Create a new GitHub (or GitLab / Bitbucket) repository.
2. Upload the contents of this project to the repository root so that `app.py`, `requirements.txt`, `Procfile`, `runtime.txt`, and the `data`, `templates`, and `static` folders are at the top level.
3. Sign in to [Render](https://render.com) and click **New +** → **Web Service**.
4. Connect the repository.
5. Confirm these settings:
   - Runtime: Python
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app --bind 0.0.0.0:$PORT`
6. You can also apply the included `render.yaml` Blueprint from the Render dashboard (**New +** → **Blueprint**).
7. Create the service and wait for the first deploy to finish.
8. Copy the public URL (for example `https://relu-data-app.onrender.com`) into the bonus field of the submission form.

No environment variables are required for the CSV data source. To switch to Supabase later, add `SUPABASE_URL` and `SUPABASE_KEY` in the Render service environment settings, and create tables named `disney_cruises` and `ingredients_companies` that use the same column names as the CSV files.
