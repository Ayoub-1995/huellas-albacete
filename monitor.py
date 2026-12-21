import requests

NTFY_URL = "https://ntfy.sh/Vidamia1"

payload = "اختبار Vidamia1 - Albacete".encode("utf-8")
headers = {
    "Title": "Vidamia1 Test",
    "Priority": "5",
    "Tags": "white_check_mark",
}

resp = requests.post(NTFY_URL, data=payload, headers=headers, timeout=15)
print("NTFY status:", resp.status_code)
print("NTFY response:", resp.text)
resp.raise_for_status()
