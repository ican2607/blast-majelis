import os
import requests

# Sementara hanya ambil data WA dari GitHub Secrets
WA_TOKEN = os.environ["WA_TOKEN"]
WA_GROUP_ID = os.environ["WA_GROUP_ID"]

with open("campaign/pesan.txt", "r", encoding="utf-8") as f:
    isi_pesan = f.read()

poster_path = "campaign/poster.jpg"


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
    kirim_wa_grup()
