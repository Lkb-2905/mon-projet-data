from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()


@app.get("/")
def root():
    return {"status": "webserv running"}


@app.get("/ip/{ip}")
def geolocate_ip(ip: str):
    url = f"https://ip.circl.lu/geolookup/{ip}"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=503, detail=f"Erreur API CIRCL: {e}")
    except ValueError:
        raise HTTPException(status_code=500, detail="Réponse non JSON")

    # L’API CIRCL renvoie une LISTE
    if not isinstance(data, list) or len(data) == 0:
        raise HTTPException(status_code=404, detail="IP non trouvée")

    info = data[0]  # premier résultat

    return {
        "ip": info.get("ip"),
        "country": info.get("country", {}).get("iso_code"),
        "city": info.get("city"),
        "latitude": info.get("location", {}).get("latitude"),
        "longitude": info.get("location", {}).get("longitude"),
        "organization": info.get("organization"),
        "asn": info.get("asn"),
    }
