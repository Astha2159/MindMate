# MindMate Enhancements

This documents everything added/changed on top of the original build, and
what you still need to configure before a real deployment.

## 1. Security hardening
- **CSRF protection** on every form (Flask-WTF). The chatbot's JSON API call
  now sends the token via an `X-CSRFToken` header (see `base.html` meta tag
  + `script.js`).
- **Rate limiting** (Flask-Limiter) on login, admin login, register,
  forgot-password, resend-verification, and the chatbot API, to blunt
  brute-force and spam.
- **Secure session cookies**: `HttpOnly`, `SameSite=Lax`, and `Secure` when
  `ENV=production` (requires HTTPS).
- **No more insecure defaults in production**: `config.py` now *refuses to
  start* if `SECRET_KEY` or `MYSQL_PASSWORD` are unset while `ENV=production`,
  instead of silently falling back to the old hardcoded values.
- **Password strength check** on register/reset: 8+ characters, letter + number.
- **Email verification** (`/verify/<token>`, `/resend-verification`) and
  **password reset** (`/forgot-password`, `/reset-password/<token>`) flows,
  using single-use, expiring, randomly generated tokens (see `auth_tokens.py`).
  Verification is *optional* by default (`REQUIRE_EMAIL_VERIFICATION=false`)
  so the app still works without SMTP configured -- flip it on once mail is set up.
- Forgot-password/resend-verification endpoints return the same message
  whether or not the email exists, so they can't be used to enumerate accounts.

### New environment variables
```
ENV=production                  # enables the production-only checks above
SECRET_KEY=...                  # required in production
MYSQL_PASSWORD=...              # required in production
MAIL_SERVER=smtp.example.com    # omit to just log emails to the console (dev)
MAIL_PORT=587
MAIL_USERNAME=...
MAIL_PASSWORD=...
MAIL_DEFAULT_SENDER="MindMate <no-reply@yourdomain.com>"
APP_BASE_URL=https://yourdomain.com   # used to build links inside emails
REQUIRE_EMAIL_VERIFICATION=true       # once mail is confirmed working
RATELIMIT_STORAGE_URI=redis://localhost:6379   # use Redis in production; in-memory by default
```

## 2. New student-facing features
- **Journal** (`/journal`): private free-text entries with an optional mood
  tag. New `journal_entries` table.
- **Check-in streaks**: dashboard and mood tracker show a running "days in a
  row" streak computed from `mood_logs`, plus a reminder banner on the
  dashboard if you haven't logged today.
- **Dashboard charts**: mood trend and assessment-score history are now real
  Chart.js line/bar charts (the old hand-rolled canvas chart is gone).

## 3. Chatbot intelligence
- **Conversation memory**: the last few messages' sentiment are kept in the
  Flask session (not the DB) so the bot can notice a *pattern* of distress
  across a conversation, not just a single message.
- **Escalation nudge**: if several recent messages read as distress-leaning
  (simple lexicon-based scoring) without ever hitting a hard crisis keyword,
  the bot gently suggests talking to someone and surfaces the Tele MANAS
  number -- separate from, and lower-key than, the full crisis-keyword flow.
- **No back-to-back repeats**: the bot avoids giving the exact same canned
  line twice in a row when it has other options for that intent.
- Hard crisis-keyword detection is unchanged and still takes priority over
  everything else.

## 4. UI/UX
- **Dark mode** toggle in the navbar (persisted via `localStorage`, applied
  before first paint to avoid a flash of the wrong theme). Built entirely on
  the existing CSS custom-property system, so every component re-themes
  automatically.
- Chart.js (via CDN) replaces the old manual `<canvas>` drawing code for a
  more polished, consistent look across dashboard/admin charts.

## 5. Admin panel
- **CSV export** for students (`/admin/users/export.csv`) and assessments
  (`/admin/assessments/export.csv`).
- **Analytics charts** on the admin dashboard: assessment level breakdown
  (doughnut) and signups over the last 30 days (line).

## Database migration
If you already have a `mindmate` database from the old schema, run:
```
mysql -u root -p mindmate < database/migrations/001_enhancements.sql
```
This adds `is_verified` to `students` and creates `email_verifications`,
`password_resets`, and `journal_entries` without touching existing data.
Existing accounts are marked verified so nobody gets locked out.

For a fresh install, `database/schema.sql` already includes everything.

## Still worth doing next (not included here, to keep this change reviewable)
- Scheduled email/push reminders (would need APScheduler or Celery + a
  message queue -- currently the "log your mood" nudge is in-app only).
- Move rate-limit storage to Redis in production (`RATELIMIT_STORAGE_URI`) --
  the in-memory default doesn't work across multiple app workers.
- A real NLP model (or an LLM) for the chatbot instead of the intent
  classifier, if you want more open-ended conversation.
- Automated tests (pytest + a test MySQL/SQLite database).
