import random
import time
import requests
from playwright.sync_api import sync_playwright

NTFY_URL = "https://ntfy.sh/Vidamia1"
TARGET_URL = "https://icp.administracionelectronica.gob.es/icpplus/index.html"
PROVINCE = "Albacete"

NO_CITA_PHRASES = [
    "en este momento no hay citas disponibles",
    "no hay citas disponibles",
    "no hay horas disponibles",
]


def notify(title: str, message: str, priority: str = "5", tags: str = "rotating_light") -> None:
    try:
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
    except Exception as exc:
        print("NTFY error:", exc)


def check_once() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(locale="es-ES")
        page = context.new_page()

        try:
            page.goto(TARGET_URL, wait_until="domcontentloaded", timeout=30000)
            page.wait_for_timeout(2000)

            select = page.locator("select#form, select[name='form']").first
            if select.count() > 0:
                select.select_option(label=PROVINCE)
                page.wait_for_timeout(1000)
                btn = page.locator("#btnAceptar, input[type='submit']").first
                if btn.count() > 0:
                    btn.click()
                    page.wait_for_load_state("domcontentloaded", timeout=20000)
                    page.wait_for_timeout(2500)

            text = page.inner_text("body").lower()

            if any(phrase in text for phrase in NO_CITA_PHRASES):
                print("ما كايناش سيتا دابا في Albacete.")
            elif "captcha" in text or "robot" in text or "seguridad" in text:
                print("كاين تحقق/كابتشا - راجع المتصفح.")
                notify(
                    "Albacete Captcha",
                    "بان تحقق في بوابة السيتا - حلّو في المتصفح.",
                    priority="4",
                    tags="warning",
                )
            else:
                print("تغيير في الصفحة! تحقق من المتصفح.")
                notify(
                    "Albacete Cita!",
                    "تغيير في صفحة Albacete - ادخل دابا كمل الحجز.",
                    priority="5",
                    tags="rotating_light",
                )
        except Exception as exc:
            print("Check error:", exc)
        finally:
            browser.close()


if _name_ == "_main_":
    print("بدأت المراقبة المحلية لـ Albacete... (Ctrl+C للإيقاف)")
    while True:
        check_once()
        sleep_s = random.randint(240, 420)
        print(f"الفحص الجاي بعد {sleep_s // 60} د و {sleep_s % 60} ث...")
        time.sleep(sleep_s)
