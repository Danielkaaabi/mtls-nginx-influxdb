# mtls-nginx-influxdb

Projekt: mTLS med Nginx, InfluxDB och Grafana (Docker Compose)

Innehåll:
- nginx/: Nginx config och Dockerfile (envsubst injicerar INFLUX_TOKEN)
- grafana/: Datasource provisioning för InfluxDB
- client/: Python metrics client som skriver till InfluxDB via Nginx mTLS
- docker-compose.yml: Orkestrerar hela stacken
- .env.example: Miljövariabler (kopiera till .env och fyll i hemligheter)
- certs/: (tom) Generera certifikat enligt guide innan uppstart

Snabbstart:
1. Kopiera .env.example -> .env och uppdatera värden (särskilt tokens & lösenord)
2. Generera certifikat i certs/ enligt guiden i projektbeskrivningen.
3. Starta stacken: `docker compose up -d --build`
4. Testa health endpoint (från host):
   curl --cacert certs/ca-cert.pem --cert certs/client-cert.pem --key certs/client-key.pem https://localhost:8443/health

Obs: .env är i .gitignore för att skydda hemligheter.
