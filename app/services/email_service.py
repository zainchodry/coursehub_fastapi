from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
from app.config import settings

def get_mail_config() -> ConnectionConfig | None:
    if not settings.MAIL_USERNAME:
        return None
        
    return ConnectionConfig(
        MAIL_USERNAME=settings.MAIL_USERNAME,
        MAIL_PASSWORD=settings.MAIL_PASSWORD,
        MAIL_FROM=settings.MAIL_FROM or settings.MAIL_USERNAME,
        MAIL_PORT=settings.MAIL_PORT,
        MAIL_SERVER=settings.MAIL_SERVER,
        MAIL_FROM_NAME=settings.MAIL_FROM_NAME,
        MAIL_STARTTLS=settings.MAIL_STARTTLS,
        MAIL_SSL_TLS=settings.MAIL_SSL_TLS,
        USE_CREDENTIALS=settings.USE_CREDENTIALS,
        VALIDATE_CERTS=settings.VALIDATE_CERTS
    )

async def send_enrollment_email(email: str, course: str, link: str):
    conf = get_mail_config()
    if not conf:
        print(f"Email skip: Enrollment confirmed for {email} in {course}. Link: {link}")
        return

    message = MessageSchema(
        subject="Enrollment Successful",
        recipients=[email],
        body=f"""
        Your enrollment for {course} is confirmed.<br><br>

        Join WhatsApp Group:<br>
        <a href="{link}">{link}</a>
        """,
        subtype="html"
    )

    fm = FastMail(conf)
    try:
        await fm.send_message(message)
    except Exception as e:
        print(f"Failed to send email: {e}")