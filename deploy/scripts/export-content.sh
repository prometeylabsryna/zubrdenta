#!/usr/bin/env bash
# Експорт контенту CMS у fixture перед деплоєм (зберігає зміни з адмінки/локальної БД).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
OUT="${ROOT}/backend/deploy/fixtures/site_content.json"

cd "${ROOT}/backend"

python3 manage.py dumpdata \
  core.sitesettings \
  content.herosection content.aboutsection content.aboutpillar \
  content.servicessection content.service content.bracesteaser \
  content.contactssection content.breketipage content.bracketgroup content.brackettype \
  content.siteimage \
  --indent 2 \
  -o deploy/fixtures/site_content.json

echo "Експортовано: ${OUT}"
echo "Закомітьте файл перед деплоєм, якщо змінювали контент локально."
