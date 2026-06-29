#!/usr/bin/env bash
# Генерує backend/.env для production з випадковими секретами.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
ENV_FILE="${ROOT}/backend/.env"
EXAMPLE="${ROOT}/backend/.env.production.example"

if [[ -f "$ENV_FILE" ]]; then
  echo "Файл backend/.env вже існує. Видаліть його або змініть вручну."
  exit 1
fi

SECRET_KEY=$(python3 -c "import secrets; print(secrets.token_urlsafe(50))")
DB_PASSWORD=$(python3 -c "import secrets; print(secrets.token_urlsafe(24))")
ADMIN_PASSWORD=$(python3 -c "import secrets; print(secrets.token_urlsafe(16))")

cp "$EXAMPLE" "$ENV_FILE"

if [[ "$(uname)" == "Darwin" ]]; then
  sed -i '' "s|^SECRET_KEY=.*|SECRET_KEY=${SECRET_KEY}|" "$ENV_FILE"
  sed -i '' "s|^DB_PASSWORD=.*|DB_PASSWORD=${DB_PASSWORD}|" "$ENV_FILE"
  sed -i '' "s|^DJANGO_SUPERUSER_PASSWORD=.*|DJANGO_SUPERUSER_PASSWORD=${ADMIN_PASSWORD}|" "$ENV_FILE"
else
  sed -i "s|^SECRET_KEY=.*|SECRET_KEY=${SECRET_KEY}|" "$ENV_FILE"
  sed -i "s|^DB_PASSWORD=.*|DB_PASSWORD=${DB_PASSWORD}|" "$ENV_FILE"
  sed -i "s|^DJANGO_SUPERUSER_PASSWORD=.*|DJANGO_SUPERUSER_PASSWORD=${ADMIN_PASSWORD}|" "$ENV_FILE"
fi

echo "Створено backend/.env"
ln -sf backend/.env "${ROOT}/.env"
echo ""
echo "Пароль адмінки (збережіть): ${ADMIN_PASSWORD}"
echo "Логін: admin"
echo "URL адмінки: https://zubroom.com.ua/admin/"
