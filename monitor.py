import requests, hashlib, os
URL = "https://icp.administracionelectronica.gob.es/icpplus/citar"
NTFY = "https://ntfy.sh/vidamia1"
try:
    r = requests.get(URL, timeout=20, headers={"User-Agent": "Mozilla/5.0"})
    h = hashlib.md5(r.text.encode()).hexdigest()
    old = open("last.txt").read().strip() if os.path.exists("last.txt") else ""
    if h != old:
        open("last.txt", "w").write(h)
        requests.post(NTFY, data="كاين شي جديد فمواعيد البصمات ديال Albacete! دخول دابا للسيت الرسمي".encode('utf-8'), headers={"Title": "موعد بصمات جديد - Albacete"})
    print("done")
except Exception as e:
    print(e)
