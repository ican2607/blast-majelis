import os
import smtplib
from email.message import EmailMessage
import requests

# Ambil data rahasia dari GitHub Secrets
OUTLOOK_EMAIL = os.environ["OUTLOOK_EMAIL"]
OUTLOOK_PASSWORD = os.environ["OUTLOOK_PASSWORD"]
TARGET_EMAILS = [e.strip() for e in os.environ["TARGET_EMAILS"].split(",") if e.strip()]

WA_TOKEN = os.environ["WA_TOKEN"]
WA_GROUP_ID = os.environ["WA_GROUP_ID"]

with open("campaign/pesan.txt", "r", encoding="utf-8") as f:
    isi_pesan = f.read()

poster_path = "campaign/poster.jpg"


def kirim_outlook():
    msg = EmailMessage()
    msg["Subject"] = "Campaign Donasi Harian Majelis"
    msg["From"] = OUTLOOK_EMAIL
    msg["To"] = ", ".join(TARGET_EMAILS)
    msg.set_content(isi_pesan)

    if os.path.exists(poster_path):
        with open(poster_path, "rb") as img:
            msg.add_attachment(
                img.read(), maintype="image", subtype="jpeg", filename="poster.jpg"
            )

    with smtplib.SMTP("smtp.office365.com", 587) as server:
        server.starttls()
        server.login(OUTLOOK_EMAIL, OUTLOOK_PASSWORD)
        server.send_message(msg)
    print("Email Outlook terkirim!")


def kirim_wa_grup():
    url = "https://api.fonnte.com/send"
    headers = {"Authorization": WA_TOKEN}
    payload = {
        "target": WA_GROUP_ID,
        "message": isi_pesan,
    }
    if os.path.exists(poster_path):
        with open(poster_path, "rb") as img:
            files = {"file": ("poster.jpg", img, "image/jpeg")}
            res = requests.post(url, headers=headers, data=payload, files=files)
    else:
        res = requests.post(url, headers=headers, data=payload)
    print("Status WA:", res.text)


if __name__ == "__main__":
    kirim_outlook()
    kirim_wa_grup()
