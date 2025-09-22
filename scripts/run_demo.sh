
#!/usr/bin/env bash
set -e
cp .env.example .env || true
docker compose up -d --build
echo "Waiting for services to initialize..."
sleep 6
echo "Creating demo user via API..."
curl -s -X POST http://localhost:8000/api/auth/register -H "Content-Type: application/json" -d '{"email":"admin@example.com","password":"password"}' || true
echo "Demo setup complete. Visit http://localhost:3000"
