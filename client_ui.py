import requests
import webbrowser
from nicegui import ui

SERVER_URL = "http://127.0.0.1:8000"


def localiser_ip():
    ip = ip_input.value.strip()

    if not ip:
        ui.notify("Veuillez entrer une adresse IP", type="warning")
        return

    try:
        response = requests.get(f"{SERVER_URL}/ip/{ip}", timeout=5)

        if response.status_code != 200:
            ui.notify(f"Erreur serveur : {response.status_code}", type="negative")
            return

        data = response.json()
        result_label.text = f"Résultat : {data}"

        lat = data.get("latitude")
        lon = data.get("longitude")

        if lat and lon:
            map_url = f"https://www.openstreetmap.org/?mlat={lat}&mlon={lon}#map=10/{lat}/{lon}"
            webbrowser.open(map_url)
        else:
            ui.notify("Coordonnées GPS non disponibles", type="warning")

    except Exception as e:
        ui.notify(str(e), type="negative")


# =========================
# Interface NiceGUI
# =========================
ui.label("🌍 Géolocalisation d'adresse IP").classes("text-h4")

ip_input = ui.input("Adresse IP (ex: 8.8.8.8)")

ui.button("Localiser", on_click=localiser_ip)

result_label = ui.label("")

ui.run()
