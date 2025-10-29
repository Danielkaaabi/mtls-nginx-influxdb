Instruktioner att följa efter att du packat upp projektet:

1) Skapa .env
   cp .env.example .env
   Redigera .env och fyll i riktiga lösenord/tokens.

2) Generera certifikat
   Följ guiden i projekt-specifikationen. Skapa certs/ och lägg:
     - ca-cert.pem, ca-key.pem
     - server-cert.pem, server-key.pem
     - client-cert.pem, client-key.pem

3) Starta stacken
   docker compose up -d --build

4) Testa hälsa
   curl --cacert certs/ca-cert.pem --cert certs/client-cert.pem --key certs/client-key.pem https://localhost:${NGINX_HTTPS_PORT}/health

5) Loggar och felsökning
   docker compose logs -f nginx
   docker compose logs -f metrics-client
