import requests

NTFY = "https://ntfy.sh/Vidamia1"

msg = "اختبار ntfy بوحدو - Albacete"
resp = requests.post(
    NTFY,
    data=msg.encode("utf-8"),
    headers={
        "Title": "Vidamia1 Test",
        "Priority": "5",
        "Tags": "white_check_mark",
    },
    timeout=15,
)
print("NTFY status:", resp.status_code)
print("NTFY response:", resp.text)
