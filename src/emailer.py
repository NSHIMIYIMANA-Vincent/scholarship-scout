import smtplib
from email.message import EmailMessage
from pathlib import Path
from src.config import (
    EMAIL_ENABLED, SMTP_HOST, SMTP_PORT, EMAIL_SENDER,
    EMAIL_PASSWORD, EMAIL_RECIPIENTS
)

def send_results(csv_path, filtered):
    if not EMAIL_ENABLED:
        print("Email disabled. Set EMAIL_ENABLED=true in .env to send.")
        return False
    if not all([EMAIL_SENDER, EMAIL_PASSWORD, EMAIL_RECIPIENTS]):
        raise ValueError("Set EMAIL_SENDER, EMAIL_PASSWORD and EMAIL_RECIPIENTS.")
    msg = EmailMessage()
    msg["Subject"] = f"Scholarship Scout: {len(filtered)} open opportunities"
    msg["From"] = EMAIL_SENDER
    msg["To"] = ", ".join(EMAIL_RECIPIENTS)

    lines = ["Here are the five closest deadlines:", ""]
    if filtered.empty:
        lines.append("No opportunities passed the current filters.")
    else:
        for _, row in filtered.head(5).iterrows():
            lines.append(
                f"- {row['deadline']} | {row['title']} | {row['link']}"
            )
    lines += ["", "Please open each original call to verify eligibility and deadline."]
    msg.set_content("\n".join(lines))

    path = Path(csv_path)
    msg.add_attachment(
        path.read_bytes(),
        maintype="text",
        subtype="csv",
        filename=path.name
    )
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.send_message(msg)
    print("Email sent.")
    return True
