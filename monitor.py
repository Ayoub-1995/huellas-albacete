import requests

NTFY_URL = "https://ntfy.sh/Vidamia1"
TARGET_URL = "https://icp.administracionelectronica.gob.es/icpplus/index.html"


def send_ntfy(title, message, priority="5", tags="rotating_light"):
    resp = requests.post(
        NTFY_URL,
        data=message.encode("utf-8"),
        headers={
            "Title": title,
            "Priority": priority,
            "Tags": tags,
        },
        timeout=15,
    )
    print("NTFY status:", resp.status_code)
    resp.raise_for_status()


def main():
    try:
        resp = requests.get(TARGET_URL, timeout=20)
        print("Portal status:", resp.status_code)
        body = resp.text.lower()

        if "no hay citas disponibles" in body or "en este momento no hay citas" in body:
            print("No citas available right now.")
        else:
            send_ntfy(
                "Albacete Cita",
                "تغيير في صفحة السيتا ديال Albacete - راجعها دابا.",
                priority="5",
                tags="rotating_light",
            )
    except Exception as exc:
        print("Portal check error:", exc)
        send_ntfy(
            "Albacete Monitor Error",
            f"تعذر الوصول للموقع من GitHub: {exc}",
            priority="3",
            tags="warning",
        )


if __name__== "_main_":
    main()
