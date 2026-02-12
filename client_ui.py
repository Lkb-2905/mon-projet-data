import requests
from nicegui import ui

SERVER_URL = "http://127.0.0.1:8000"

# --- State ---
history = []

def add_to_history(data):
    # Add to top of list
    history.insert(0, data)
    history_list.refresh()

# --- UI Components ---

@ui.refreshable
def history_list():
    if not history:
        ui.label("Aucun historique").classes("text-gray-500 italic")
        return
    
    with ui.column().classes('w-full gap-2'):
        for item in history:
            with ui.card().classes("w-full p-2 bg-gray-50 border"):
                with ui.row().classes('items-center justify-between w-full'):
                    ui.label(f"{item.get('ip')}").classes("font-bold")
                    ui.icon('place', color='primary')
                
                ui.label(f"{item.get('city', '?')}, {item.get('country', '?')}").classes("text-sm")
                ui.label(f"{item.get('organization', '?')}").classes("text-xs text-gray-600 truncate")

def localiser_ip():
    ip = ip_input.value.strip()
    if not ip:
        ui.notify("Veuillez entrer une adresse IP", type="warning")
        return

    try:
        response = requests.get(f"{SERVER_URL}/ip/{ip}", timeout=5)
        
        if response.status_code != 200:
            ui.notify("IP non trouvée", type="negative")
            return

        data = response.json()
        
        # Update Map
        lat = data.get("latitude")
        lon = data.get("longitude")
        
        if lat is not None and lon is not None:
             map_view.marker(latlng=(lat, lon))
             map_view.set_center((lat, lon))
             map_view.set_zoom(10)
        else:
             ui.notify("Coordonnées non disponibles pour cette IP", type="warning")

        # Update History
        add_to_history(data)
        
        ip_input.value = "" # Clear input

    except Exception as e:
        ui.notify(f"Erreur: {str(e)}", type="negative")

# --- Layout ---
# Remove default padding/margin
ui.query('body').style('margin: 0; padding: 0;')

with ui.row().classes('w-full h-screen no-wrap gap-0'):
    # Left Panel: Controls & History
    with ui.column().classes('w-1/3 min-w-[300px] h-full p-4 bg-white shadow-xl z-10 overflow-y-auto border-r'):
        ui.label("📍 Localisation IP").classes("text-h5 font-bold text-primary mb-4")
        
        ip_input = ui.input("Adresse IP").props('outlined dense').classes('w-full').on('keydown.enter', localiser_ip)
        ui.button("Localiser", on_click=localiser_ip).classes('w-full mt-2 bg-primary text-white')
        
        ui.separator().classes('my-4')
        
        ui.label("Historique").classes("text-h6 mb-2 font-bold")
        history_list()

    # Right Panel: Map
    # We use a container for the map to ensure it takes remaining space
    with ui.column().classes('w-2/3 flex-grow h-full'):
        map_view = ui.leaflet(center=(48.8566, 2.3522), zoom=3).classes('w-full h-full')

ui.run(title="TP Localisation IP", port=8080, host="0.0.0.0", reload=False)
