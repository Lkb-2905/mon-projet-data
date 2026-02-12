from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()


@app.get("/")
def root():
    return {"status": "webserv running"}


@app.get("/ip/{ip}")
def geolocate_ip(ip: str):
    url = f"http://ip-api.com/json/{ip}"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()

        if data.get("status") != "success":
            raise HTTPException(status_code=404, detail="IP non trouvée")

        return {
            "ip": ip,
            "country": data.get("country"),
            "city": data.get("city"),
            "latitude": data.get("lat"),
            "longitude": data.get("lon"),
            "organization": data.get("org"),
            "asn": data.get("as"),
        }

    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))
