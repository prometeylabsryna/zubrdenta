# Backend — ЗубRoom

Django-бекенд для сайту `zubroom.com.ua`. Фронтенд-статика підключається з `../newdesign/`.

## Швидкий старт

```bash
cd backend
cp .env.example .env
pip3 install -r requirements.txt
python3 manage.py migrate
python3 manage.py load_initial_content
python3 manage.py createsuperuser
python3 manage.py runserver
```

## Маршрути (карта сайту)

| URL | Опис |
|-----|------|
| `/` | Головна (#about, #services1, #contacts1) |
| `/breketi/` | Брекет-система |
| `/sitemap.xml` | XML sitemap |
| `/robots.txt` | robots.txt |
| `/admin/` | Адмін-панель CMS (django-unfold) |

> **Важливо:** адмінка доступна лише через Django-сервер (`runserver` або Docker на `:8000`).  
> Статичний `python3 -m http.server` не обслуговує `/admin/`.

## Адмін-панель

Після `createsuperuser` відкрийте `/admin/`. У сайдбарі:

- **Налаштування клініки** — контакти, меню, SEO
- **Зображення** — логотип, маскоти, hero, favicon
- **Головна сторінка** — тексти та секції по блоках
- **Брекет-система** — сторінка та типи брекетів
- **Заявки** — записи з форми

## Docker (локально)

```bash
cd backend
docker compose up -d --build
```

Сайт: http://localhost:8000

## Деплой на Mirohost Cloud VPS

Проект розрахований на **Cloud VPS** з Docker ([control.mirohost.net](https://control.mirohost.net/)).  
Домен: `zubroom.com.ua`.

### 1. Створіть VPS

- Ubuntu 22.04/24.04, мінімум 2 GB RAM
- Відкрийте порти 80, 443, 22

### 2. Налаштуйте сервер

```bash
sudo bash deploy/scripts/setup-server.sh
```

### 3. Завантажте проект

```bash
git clone <repo> /srv/dentasubr
cd /srv/dentasubr
bash deploy/scripts/generate-env.sh   # створить backend/.env з паролями
```

### 4. DNS

A-запис `zubroom.com.ua` → IP VPS  
A-запис `www.zubroom.com.ua` → IP VPS

### 5. Запуск

```bash
bash deploy/scripts/deploy.sh
```

Після запуску:
- Сайт: https://zubroom.com.ua/
- Адмінка: https://zubroom.com.ua/admin/
- Логін/пароль — з виводу `generate-env.sh`

### Оновлення

```bash
cd /srv/dentasubr
git pull
bash deploy/scripts/deploy.sh
```

### Структура production

| Сервіс | Роль |
|--------|------|
| `web` | Django + Gunicorn |
| `db` | PostgreSQL 16 |
| `caddy` | HTTPS (Let's Encrypt), static/media |

Фото з `newdesign/assets/` збираються через `collectstatic`.  
Завантажені в адмінці — у volume `media/`.

### Збереження контенту при деплої

| Що | Як зберігається |
|----|-----------------|
| Тексти, контакти, брекети (CMS) | `backend/deploy/fixtures/site_content.json` — імпорт при **першому** запуску |
| Шаблони (футер, PrometeyLabs тощо) | `backend/templates/` — у Docker-образі при кожному `deploy.sh` |
| Стилі футера | `newdesign/css/brand-footer.css` → `collectstatic` при старті контейнера |
| Зміни після деплою в адмінці | PostgreSQL volume — не перезаписується |
| Фото з адмінки | Volume `media_volume` |

Перед завантаженням на сервер (якщо змінювали контент локально в адмінці):

```bash
bash deploy/scripts/export-content.sh
```

`load_initial_content` лише **додає** відсутні записи, не перезаписує існуючі.

### Рекомендований тариф

**Cloud E-12** (2 vCPU, 4 GB RAM, 40 GB SSD) — достатньо для проєкту.

## Моделі

- **SiteSettings** — контакти, соцмережі, карта
- **HeroSection, AboutSection, AboutPillar** — головна
- **Service** — 5 послуг
- **BracesTeaser** — тизер брекетів
- **BreketiPage, BracketGroup, BracketType** — сторінка брекетів
- **AppointmentRequest** — заявки з форми
