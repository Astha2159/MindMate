# MindMate — AI-Powered Mental Wellness Companion for College Students

MindMate is a full-stack Flask + MySQL wellness app with three real, trained
machine-learning models: a wellness-risk classifier, a journal tone/safety
analyzer, and a personalized activity-recommendation engine.

> **Not a medical device.** MindMate is a wellness support tool and does not
> replace a qualified mental-health professional. See `datasets/README.md`
> and `templates/crisis-support.html` for the safety framing built into the app.

---

## 1. Quick Start (fastest — no MySQL required)

For local testing without setting up MySQL, use the built-in SQLite dev mode.

```bash
cd MindMate
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# edit .env and set: DB_ENGINE=sqlite

python app.py
# visit http://localhost:5000
```

The SQLite database file is created automatically at
`database/mindmate_dev.db` on first run, seeded with the wellness-activity
catalog, badges, and crisis resources from `database/schema_sqlite.sql`.

To create an admin account for `/admin-login`:
```bash
python create_admin.py
```

---

## 2. Production Setup (MySQL)

```bash
mysql -u root -p < database/schema.sql
```

Edit `.env`:
```
DB_ENGINE=mysql
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=mindmate
```

Then:
```bash
pip install -r requirements.txt
python create_admin.py
python app.py
```

---

## 3. Training the ML Models

Trained model artifacts already ship in `ml/saved_models/` (trained on the
three datasets in `datasets/`), so the app runs out of the box. To retrain:

```bash
python ml/train_risk_model.py           # Model 1 — Wellness Risk (Random Forest, ~0.99 weighted F1)
python ml/train_emotion_model.py        # Model 2 — Journal tone + silent safety-flag classifier
python ml/train_recommendation_model.py # Model 3 — Content-based recommendation catalog
```

See `datasets/README.md` for full documentation on each dataset: source,
license status, column mapping, preprocessing, and — importantly — the
**limitations and ethical framing** behind each model (especially Model 2,
which is trained partly on a dataset containing a "Suicidal" text label; see
that README for exactly how MindMate handles that responsibly).

---

## 4. Project Structure

```
MindMate/
├── app.py                  # Flask entrypoint, page routes, login_required
├── config.py                # Env-driven configuration
├── create_admin.py          # One-time admin account seeding script
├── requirements.txt
├── .env.example
│
├── database/
│   ├── schema.sql            # MySQL schema (production)
│   ├── schema_sqlite.sql     # SQLite schema (local dev)
│   └── db.py                 # DB access layer, parameterized queries only
│
├── routes/                  # Flask blueprints (API layer)
│   ├── auth_routes.py         # register/login/logout, password hashing
│   ├── assessment_routes.py   # wellness assessment -> ML risk prediction
│   ├── mood_routes.py
│   ├── journal_routes.py      # journal -> NLP model -> safety-flag routing
│   ├── chatbot_routes.py      # pluggable AI provider (rule-based by default)
│   ├── wellness_routes.py     # activity sessions, streaks, badges
│   ├── game_routes.py         # Calm Zone game sessions
│   ├── recommendation_routes.py
│   └── admin_routes.py        # anonymized stats only — never raw journals
│
├── ml/
│   ├── preprocessing.py
│   ├── train_risk_model.py
│   ├── train_emotion_model.py
│   ├── train_recommendation_model.py
│   ├── risk_prediction.py      # live inference wrapper
│   ├── emotion_model.py        # live inference wrapper
│   ├── recommendation_model.py # live inference wrapper
│   └── saved_models/           # trained .pkl / .json artifacts
│
├── datasets/
│   ├── dataset_1_student_stress.csv
│   ├── dataset_2_student_mental_health.csv
│   ├── dataset_3_mental_health_text.csv
│   └── README.md              # full dataset documentation & ethics notes
│
├── templates/                # 25 standalone HTML pages (no template inheritance)
└── static/
    ├── css/                   # design system: variables.css, base.css, + page CSS
    ├── js/                    # one JS file per page/feature, fetch()-based API calls
    └── images/, audio/
```

---

## 5. What's real vs. what's a reasonable placeholder

Being upfront about scope, per the project's own data-ethics section:

- **Real and trained**: all three ML models, trained on the three uploaded
  datasets — not synthetic placeholder data. Metrics are logged to
  `ml/saved_models/*_metrics.json`.
- **Real and working**: auth (hashed passwords, sessions), mood tracking,
  journaling with live NLP analysis, activity/game session logging, streaks,
  badges, MindPoints, the recommendation engine, and the admin analytics
  panel (anonymized only).
- **Rule-based by default, pluggable**: the chatbot ships with a built-in
  supportive rule-based responder (no external API key needed) and a clean
  service layer (`routes/chatbot_routes.py`) to swap in a real LLM provider
  by setting `AI_PROVIDER` and `AI_API_KEY` in `.env`.
- **Placeholder images**: hero/section imagery uses Unsplash URLs for
  prototyping, centralized in each template's `<img>` tags, ready to swap
  for licensed local assets in `static/images/` before any real deployment.
- **Ambient audio**: `static/audio/` is provisioned but empty — add your own
  licensed ambient tracks for the Naam Jap session if desired.

---

## 6. Testing

A quick manual smoke test via Flask's test client (no server needed):

```bash
python -c "
from app import app
c = app.test_client()
c.post('/api/register', json={'full_name':'Test','email':'t@t.com','password':'password123','confirm_password':'password123'})
print(c.post('/api/assessment', json={'sleep_quality':3,'stress_level':3,'academic_pressure':3,'anxiety_score':3,'self_esteem':3,'social_support':3,'study_load':3,'concentration':3,'energy':3,'mood':3,'career_concern':3,'lifestyle':3}).get_json())
"
```

For real browser testing, run `python app.py` and visit
`http://localhost:5000`. Register → complete the assessment → log a mood →
write a journal entry → try a Calm Zone game → check `/progress`.
