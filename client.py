import requests


class GeoClient:
    def __init__(self, host: str):
        self.host = host

    def query_ip(self, ip: str):
        url = f"{self.host}/ip/{ip}"
        response = requests.get(url, timeout=5)

        if response.status_code != 200:
            raise Exception(f"Erreur {response.status_code}: {response.text}")

        return response.json()


# ===============================
# Programme principal (OBLIGATOIRE)
# ===============================
if __name__ == "__main__":
    # Adresse de ton serveur FastAPI local
    host = "http://127.0.0.1:8000"

    client = GeoClient(host)

    result = client.query_ip("8.8.8.8")

    print("Résultat reçu du serveur :")
    print(result)
