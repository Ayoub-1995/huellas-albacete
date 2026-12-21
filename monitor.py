import hashlib
import os
import requests

URL = "https://icp.administracionelectronica.gob.es/icpplus/citar"
NTFY = "https://ntfy.sh/Vidamia1"

try:
    r = requests.get(URL, timeout=20, headers={"User-Agent": "Mozilla/5.0"})
    h = hashlib.md5(r.text.encode("utf-8")).hexdigest()
    old = open("last.txt").read().strip() if os.path.exists("last.txt") else ""

    if h != old:
        open("last.txt", "w").write(h)
        msg = "كاين شي جديد فمواعيد البصمات ديال Albacete! حول دابا للسيت الرسمي"
        resp = requests.post(
            NTFY,
            data=msg.encode("utf-8"),
            headers={
                "Title": "Albacete - Huellas Alert",
                "Priority": "5",
                "Tags": "rotating_light,calendar",
                "Click": URL,
            },
            timeout=15,
        )
        print("NTFY status:", resp.status_code, resp.text)
    print("done")
except Exception as e:
    print("ERROR:", e)
    raise
