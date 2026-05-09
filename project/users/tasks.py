from time import sleep
from celery import shared_task


@shared_task
def delayed_print(text: str) -> str:
    """Wait 10 seconds, then print the provided text."""
    sleep(10)
    print(text)
    return f"Printed: {text}"


@shared_task
def fake_send_email(email: str) -> str:
    """Simulate sending an email by printing a confirmation message."""
    print(f"Email successfully sent to {email}")
    return f"Email sent to {email}"
