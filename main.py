import os
import time
import requests

token = os.environ.get("WA_TOKEN")
target = os.environ.get("WA_GROUP_ID")

with open("campaign/pesan.txt", "r", encoding="utf-8") as f:
    pesan = f.read()

url = "https://api.fonnte.com/send"
headers = {"Authorization": token}

# Pakai URL raw GitHub langsung + anti-cache (?t=...)
poster_url = f"https://raw.githubusercontent.com/ican2607/blast-majelis/main/campaign/poster.jpg?t={int(time.time())}"

data = {
    "target": target,
    "message": pesan,
    "url": poster_url,
}

response = requests.post(url, headers=headers, data=data)
print("Poster URL:", poster_url)
print("Status WA:", response.text)
