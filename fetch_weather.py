import datetime
import json
import os

import requests
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv

# 🌿 Lade .env Datei (für Sicherheit)
load_dotenv()

# === 1. API Call ===
API_URL = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 47.37,
    "longitude": 8.55,
    "hourly": "temperature_2m,shortwave_radiation"
}

response = requests.get(API_URL, params=params)
data = response.json()

# === 2. Dateiname mit Timestamp ===
now = datetime.datetime.utcnow()
date_path = now.strftime("year=%Y/month=%m/day=%d")
file_name = f"weather_{now.strftime('%Y%m%dT%H%M%S')}.json"

# === 3. Verbindung zu Azure Storage ===
connect_str = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
container_name = "data"   # oder wie du deinen Container genannt hast
blob_path = f"raw/weather/{date_path}/{file_name}"

blob_service_client = BlobServiceClient.from_connection_string(connect_str)
blob_client = blob_service_client.get_blob_client(container=container_name, blob=blob_path)

# === 4. Upload JSON ===
blob_client.upload_blob(json.dumps(data), overwrite=True)
print(f"✅ Wetterdaten gespeichert unter: {blob_path}")
