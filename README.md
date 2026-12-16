# 🧠 Insight360

Personality DNA analyzer built with **Streamlit + Plotly + scikit-learn**.

**Features**
- 40 questions in 4 categories (Social Intelligence, Personality Core, Leadership, Growth & Goals) – sliders from 1 to 10 in half-point steps (e.g. 3.5)
- Personality type (16 types), AI confidence gauge, 4-dimension split bars, KPI cards
- **Personality DNA helix** – every rung is a trait, coloured by Elite / Average / Needs-Improvement level
- **Top 3 careers** picked from 62 careers, each with the reasons it fits
- **3 Power-Up Missions** – daily habit, weekly challenge and badge for your 3 weakest traits
- Downloadable report (.txt) and scores (.csv), one-click **New person / Reset**
- 🤖 **AI Text Analyzer** – ML model (TF-IDF + 32 engineered features, trained on 8,675 users) predicts type from your writing
- Animations: gradient title, pop-in type letters, growing bars, progress sequence, balloons
- Built-in "How To Use" guide

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Files
| File | Purpose |
|---|---|
| `app.py` | the Streamlit app |
| `ml_engine.py` | feature pipeline + prediction for the text model |
| `mindscope_model.joblib` | trained model (optional – the sliders work without it) |
| `train_model.py` | re-train the model: `python train_model.py mbti_1.csv` |
| `.streamlit/config.toml` | dark theme |

## Deploy free on Streamlit Community Cloud
1. Push this folder to a GitHub repo (keep `mindscope_model.joblib` in the root).
2. Go to https://share.streamlit.io → **New app** → pick the repo, branch `main`, main file `app.py` → **Deploy**.
3. If the model fails to load (scikit-learn version mismatch), run `python train_model.py mbti_1.csv` locally and commit the new `.joblib`.

> For self-reflection and learning only – not a clinical, hiring or diagnostic tool.
