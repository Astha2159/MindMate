"""
Thin wrapper around Flask-Mail for verification / password-reset emails.

If MAIL_SERVER isn't configured (e.g. local dev), messages are printed to
the console instead of sent, so the app is usable out-of-the-box without
SMTP credentials. Set MAIL_SERVER/MAIL_USERNAME/MAIL_PASSWORD env vars to
send real email in production.
"""

import logging
from flask_mail import Mail, Message

logger = logging.getLogger("mindmate.mail")
mail = Mail()


def init_mail(app):
    mail.init_app(app)


def _send_or_log(app, subject, recipient, body):
    if app.config.get("MAIL_SERVER"):
        msg = Message(subject=subject, recipients=[recipient], body=body)
        mail.send(msg)
    else:
        logger.warning(
            "MAIL_SERVER not configured -- printing email instead of sending.\n"
            "--------------------------------------------------------------\n"
            "To: %s\nSubject: %s\n\n%s\n"
            "--------------------------------------------------------------",
            recipient, subject, body,
        )


def send_verification_email(app, student, link):
    body = (
        f"Hi {student['full_name']},\n\n"
        f"Welcome to MindMate! Please confirm your email address by visiting:\n"
        f"{link}\n\n"
        f"This link expires in 24 hours. If you didn't create this account, ignore this email.\n"
    )
    _send_or_log(app, "Verify your MindMate account", student["email"], body)


def send_password_reset_email(app, student, link):
    body = (
        f"Hi {student['full_name']},\n\n"
        f"We received a request to reset your MindMate password. Visit the link below to choose a new one:\n"
        f"{link}\n\n"
        f"This link expires in 1 hour. If you didn't request this, you can safely ignore this email --"
        f" your password will not be changed.\n"
    )
    _send_or_log(app, "Reset your MindMate password", student["email"], body)
