import os
import requests

token = os.environ.get("WA_TOKEN")
target = os.environ.get("WA_GROUP_ID")

with open("campaign/pesan.txt", "r", encoding="utf-8") as f:
    pesan = f.read()

url = "https://api.fonnte.com/send"
headers = {"Authorization": token}
data = {
    "target": target,
    "message": pesan,
}

poster_path = "campaign/poster.jpg"
if os.path.exists(poster_path):
    print("Poster ditemukan! Mengirim bersama gambar...")
    with open(poster_path, "rb") as img:
        files = {"file": ("poster.jpg", img, "image/jpeg")}
        response = requests.post(url, headers=headers, data=data, files=files)
else:
    print("Poster TIDAK ditemukan di:", poster_path)
    response = requests.post(url, headers=headers, data=data)

print("Status WA:", response.text)
