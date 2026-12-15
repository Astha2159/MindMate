"""
Secure, single-use tokens for email verification and password reset.
Tokens are random (not guessable) and checked against a DB row with an
expiry + used flag, so a token can't be replayed after it's consumed.
"""

import secrets
from datetime import datetime, timedelta


def _new_token():
    return secrets.token_urlsafe(32)


def create_email_verification_token(query, student_id, ttl_hours=24):
    token = _new_token()
    expires_at = datetime.utcnow() + timedelta(hours=ttl_hours)
    query(
        "INSERT INTO email_verifications (student_id, token, expires_at) VALUES (%s,%s,%s)",
        (student_id, token, expires_at),
    )
    return token


def create_password_reset_token(query, student_id, ttl_hours=1):
    token = _new_token()
    expires_at = datetime.utcnow() + timedelta(hours=ttl_hours)
    query(
        "INSERT INTO password_resets (student_id, token, expires_at) VALUES (%s,%s,%s)",
        (student_id, token, expires_at),
    )
    return token


def consume_email_verification_token(query, token):
    """Returns student_id if valid & unused & unexpired, else None. Marks it used."""
    row = query(
        """SELECT id, student_id FROM email_verifications
           WHERE token=%s AND used=FALSE AND expires_at > UTC_TIMESTAMP()""",
        (token,), fetchone=True,
    )
    if not row:
        return None
    query("UPDATE email_verifications SET used=TRUE WHERE id=%s", (row["id"],))
    return row["student_id"]


def consume_password_reset_token(query, token):
    """Returns student_id if valid & unused & unexpired, else None. Marks it used."""
    row = query(
        """SELECT id, student_id FROM password_resets
           WHERE token=%s AND used=FALSE AND expires_at > UTC_TIMESTAMP()""",
        (token,), fetchone=True,
    )
    if not row:
        return None
    query("UPDATE password_resets SET used=TRUE WHERE id=%s", (row["id"],))
    return row["student_id"]
