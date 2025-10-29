import os
import time
import random
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS
import urllib3
import ssl

# Disable SSL warnings for self-signed certificates
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Config från env
NGINX_HOST = os.getenv("NGINX_HOST", "nginx-mtls")
NGINX_PORT = os.getenv("NGINX_PORT", "443")
INFLUX_ORG = os.getenv("INFLUX_ORG", "tutorial")
INFLUX_BUCKET = os.getenv("INFLUX_BUCKET", "metrics")

print("InfluxDB mTLS Client")  
print(f"Connecting to InfluxDB via Nginx at {NGINX_HOST}:{NGINX_PORT}")
print(f"Using InfluxDB Org: {INFLUX_ORG}, Bucket: {INFLUX_BUCKET}")

# mTLS certs
CA_CERT = "/app/certs/ca-cert.pem"
CLIENT_CERT = "/app/certs/client-cert.pem"
CLIENT_KEY = "/app/certs/client-key.pem"

# Verify certificates exist
print("Checking certificates...")
for cert_file in [CA_CERT, CLIENT_CERT, CLIENT_KEY]:
    if os.path.exists(cert_file):
        print(f"✓ Found: {cert_file}")
    else:
        print(f"✗ Missing: {cert_file}")

print("Setting up InfluxDB client with mTLS...")
url = f"https://{NGINX_HOST}:{NGINX_PORT}"

# Skapa SSL context som matchar hostname
ssl_context = ssl.create_default_context(cafile=CA_CERT)
ssl_context.load_cert_chain(certfile=CLIENT_CERT, keyfile=CLIENT_KEY)
ssl_context.check_hostname = True

try:
    client = InfluxDBClient(
        url=url,
        org=INFLUX_ORG,
        token="",  # Nginx injicerar token
        ssl_ca_cert=CA_CERT,
        cert_file=CLIENT_CERT,
        cert_key_file=CLIENT_KEY,
        verify_ssl=True,
        ssl_context=ssl_context
    )
    
    # Test connection
    health = client.health()
    print(f"✓ InfluxDB health: {health.status}")
    
except Exception as e:
    print(f"✗ Failed to initialize InfluxDB client: {e}")
    exit(1)

write_api = client.write_api(write_options=SYNCHRONOUS)
print("✓ InfluxDB client setup complete.")

battery = 100.0
drain_per_step = 0.5
interval = 10

print(f"🚀 Starting battery metrics simulation...")

while True:
    try:
        # Simulera batterinivå som sjunker långsamt
        battery = max(0.0, battery - drain_per_step)

        point = (
            Point("battery_metrics")
            .tag("device", "arduino-temp-sensor")
            .field("battery_level", battery)
        )

        write_api.write(bucket=INFLUX_BUCKET, org=INFLUX_ORG, record=point)
        print(f"🔋 Wrote battery level: {battery:.2f}%")

    except Exception as e:
        print(f"✗ Error writing battery metrics: {e}")
        print("Retrying in 30 seconds...")
        time.sleep(30)
        continue

    time.sleep(interval)