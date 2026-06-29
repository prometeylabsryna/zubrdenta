#!/usr/bin/env bash
# Початкове налаштування Ubuntu VPS на Mirohost Cloud
set -euo pipefail

if [[ "$(id -u)" -ne 0 ]]; then
  echo "Запустіть від root: sudo bash deploy/scripts/setup-server.sh"
  exit 1
fi

export DEBIAN_FRONTEND=noninteractive

apt-get update
apt-get install -y ca-certificates curl git ufw

if ! command -v docker >/dev/null 2>&1; then
  curl -fsSL https://get.docker.com | sh
fi

ufw allow OpenSSH
ufw allow 80/tcp
ufw allow 443/tcp
ufw --force enable

echo ""
echo "Docker: $(docker --version)"
echo "Docker Compose: $(docker compose version)"
echo ""
echo "Далі:"
echo "  1. Клонуйте проект у /srv/dentasubr"
echo "  2. bash deploy/scripts/generate-env.sh"
echo "  3. Налаштуйте DNS A-запис zubroom.com.ua → IP цього сервера"
echo "  4. bash deploy/scripts/deploy.sh"
