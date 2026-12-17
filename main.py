import os
import requests

token = os.environ.get("WA_TOKEN")
target = os.environ.get("WA_GROUP_ID")

# Baca teks pesan
with open("campaign/pesan.txt", "r", encoding="utf-8") as f:
    pesan = f.read()

url = "https://api.fonnte.com/send"
headers = {"Authorization": token}
data = {
    "target": target,
    "message": pesan,
}

# Kirim beserta file poster jika ada
poster_path = "campaign/poster.jpg"
if os.path.exists(poster_path):
    with open(poster_path, "rb") as img:
        files = {"file": ("poster.jpg", img, "image/jpeg")}
        response = requests.post(url, headers=headers, data=data, files=files)
else:
    response = requests.post(url, headers=headers, data=data)

print("Status WA:", response.text)
