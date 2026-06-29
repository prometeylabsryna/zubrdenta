#!/usr/bin/env bash
# Деплой на Mirohost Cloud VPS (https://control.mirohost.net/)
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

if [[ ! -f backend/.env ]]; then
  echo "Спочатку створіть backend/.env:"
  echo "  bash deploy/scripts/generate-env.sh"
  exit 1
fi

ln -sf backend/.env .env

set -a
# shellcheck disable=SC1091
source backend/.env
set +a

COMPOSE="docker compose -f docker-compose.prod.yml --env-file backend/.env"

if [[ "${SKIP_EXPORT:-}" != "1" ]] && [[ -f backend/db.sqlite3 ]]; then
  if python3 -c "import decouple" 2>/dev/null; then
    echo "==> Експорт CMS-контенту з локальної БД..."
    bash deploy/scripts/export-content.sh
  else
    echo "==> Експорт пропущено (на сервері використовується deploy/fixtures/site_content.json)"
  fi
fi

echo "==> Збірка образів..."
$COMPOSE build --pull

echo "==> Запуск контейнерів (перезбірка web)..."
$COMPOSE up -d --build --force-recreate web
$COMPOSE up -d caddy db

echo "==> Статус..."
$COMPOSE ps

echo ""
echo "Готово. Перевірте:"
echo "  https://${DOMAIN:-zubroom.com.ua}/"
echo "  https://${DOMAIN:-zubroom.com.ua}/admin/"
echo ""
echo "Логи: $COMPOSE logs -f web caddy"
