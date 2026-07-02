---
name: visual-sitemap
description: >-
  Створює та підтримує візуальну карту сайту (HTML + PDF + XML) для односторінкових
  сайтів з анкорами. Використовувати при запитах «карта сайту», sitemap-visual,
  sitemap-stom-onishchuk.pdf, структура URL, перевірка відповідності сайту карті.
disable-model-invocation: true
---

# Скіл: візуальна карта сайту (dentasubr / ЗубRoom)

## Коли застосовувати

- Створення або оновлення карти сайту для клієнтського проєкту
- Перевірка, чи фронтенд/бекенд відповідає затвердженій структурі
- Генерація PDF-документа для замовника
- Синхронізація `sitemap.xml`, `sitemap-visual.html`, PDF і Django routes

## Артефакти проєкту (триєдність)

| Файл | Призначення |
|------|-------------|
| `newdesign/sitemap.xml` | SEO sitemap (urlset) — 5 URL |
| `newdesign/sitemap-visual.html` | Джерело правди для візуалу та структури |
| `newdesign/sitemap-stom-onishchuk.pdf` | PDF для замовника (генерується з HTML) |
| `newdesign/robots.txt` | Посилання `Sitemap: https://{domain}/sitemap.xml` |
| `backend/src/core/sitemaps.py` | Django sitemap (лише реальні сторінки) |

**Правило:** будь-яка зміна структури → оновити HTML → XML → PDF → перевірити сайт.

---

## Як була розроблена карта (хронологія)

### 1. Аналіз live-сайту (17.06.2026)

- Джерело: `stom-onishchuk.com.ua` (Weblium, one-page + `/breketi`)
- Метод: браузерний обхід меню, футера, секцій головної
- Результат: дерево ROOT → 4 гілки (Про нас, Послуги, Брекет-система, Контакти)

### 2. Виправлення `sitemap.xml`

- **Проблема:** файл був `sitemap-index`, що посилався на неіснуючий `sitemap_pages.xml`
- **Рішення:** замінити на повний `<urlset>` з 5 записами

### 3. Візуальна HTML-карта

- Окремий self-contained HTML (`sitemap-visual.html`) — не частина сайту
- Inline CSS, шрифт Montserrat (окремо від Rubik на сайті — це документ, не UI)
- Дерево + таблиця URL + блок зовнішніх контактів

### 4. PDF через Chrome headless

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless --disable-gpu --no-sandbox \
  --print-to-pdf="newdesign/sitemap-stom-onishchuk.pdf" \
  --print-to-pdf-no-header --no-pdf-header-footer \
  "file:///ABSOLUTE_PATH/newdesign/sitemap-visual.html"
```

### 5. Версія 1.1 — правки замовника

| Розділ | v1.0 (помилка) | v1.1 (затверджено) |
|--------|----------------|-------------------|
| Про нас | 3 підрозділи (+ «Зручне розташування») | 2: Індивідуальний підхід, Комфорт та турбота |
| Послуги | 8 (з live Weblium) | 5 у фіксованому порядку |
| Брекети | «Брекет-системи» | «Брекет-система» (однина) |
| Контакти | «Форма зворотного зв'язку» | «Кнопка «Подзвонити»» |

### 6. Реалізація фронтенду за картою

- `index.html`: `#about`, `#services1`, `#contacts1`
- `breketi/index.html`: 5 підрозділів (3 матеріал + 2 кріплення)
- Прибрано зайві секції, яких не було в карті (окремий банер брекетів, «Чому ми», форма)

### 7. Django-бекенд

- `StaticViewSitemap`: лише `/` і `/breketi/` (без anchor URL — Google їх ігнорує)
- `robots.txt`: динамічний через `request.build_absolute_uri`

### 8. Міграція домену

- `stom-onishchuk.com.ua` → `zubroom.com.ua` у HTML/XML
- PDF-файл **зберіг стару назву** `sitemap-stom-onishchuk.pdf` — не перейменовувати без запиту

---

## Відомі проблеми та як їх уникати

### Проблеми при розробці

1. **Автоаналіз live ≠ затверджена карта**  
   Weblium показував 8 послуг; замовник затвердив 5. Завжди погоджувати підрозділи окремо.

2. **Розбіжність Django XML vs static XML**  
   Static `sitemap.xml` містить `#about`, `#services1`, `#contacts1`.  
   Django `sitemaps.py` — тільки `core:home` і `content:breketi`.  
   **Не дублювати anchors у Django** без явної вимоги.

3. **Палітра карти ≠ палітра сайту**  
   Карта: navy `#1a3a5c`, orange `#e8910a`, Montserrat.  
   Сайт: `--color-brand: #f37021`, Rubik. Це нормально — карта є документом-специфікацією.

4. **Горизонтальна лінія дерева — magic values**  
   `left:calc(10% + 30px); right:calc(10% + 30px)` — ламається при зміні кількості колонок.  
   При додаванні гілки — перерахувати відступи вручну або перейти на SVG-конектори.

5. **Немає mobile/tablet адаптації в `sitemap-visual.html`**  
   Є лише `@media print`. Для перегляду в браузері на мобільному дерево стискається.  
   Для PDF це не критично; для web-перегляду — додати `@media (max-width: 768px)` з вертикальним стеком.

6. **PDF text extraction ламає URL**  
   При читанні PDF через pypdf URL розбиваються пробілами (`# a b o u t`).  
   **Джерело правди — `sitemap-visual.html`**, не PDF.

7. **Агенти «не знаходять» PDF**  
   Файл існує в `newdesign/sitemap-stom-onishchuk.pdf`. Завжди перевіряти Glob перед висновком.

8. **Розсинхрон після ребрендингу**  
   Назва «ЗубRoom» у visual HTML, старий домен у назві PDF. Оновлювати всі три файли разом.

9. **Клас `contacts__cards--sitemap` на сайті**  
   Це layout-клас секції контактів (3 картки), **не** посилання на документ карти. Не плутати.

---

## Структура сайту v1.1 (затверджена)

```
ROOT: /  (пріоритет 1.0, weekly)
├── #about  (0.6, monthly)
│   ├── Індивідуальний підхід
│   └── Комфорт та турбота
├── #services1  (0.8, monthly)
│   ├── Ортодонтія
│   ├── Терапевтична стоматологія
│   ├── Ортопедична стоматологія
│   ├── Хірургічна стоматологія
│   └── Дитяча стоматологія
├── /breketi  (0.8, monthly) — ОКРЕМА СТОРІНКА
│   ├── [За матеріалом] Металеві / Керамічні / Сапфірові
│   └── [За кріпленням] Лігуючі / Самолігуючі
└── #contacts1  (0.7, monthly)
    ├── +38 (095) 529 7255
    ├── вул. Кравчука, 17, Луцьк
    ├── Пн–Пт: 08:00–22:00
    ├── Кнопка «Подзвонити»
    └── Google Maps

Зовнішні (не в sitemap.xml):
Instagram, Telegram, email stom.onishchuk@gmail.com
```

**Підсумок:** 5 URL · 2 сторінки · 3 анкори

---

## Візуальна система карти

### Шрифти

| Елемент | Шрифт | Розмір | Вага |
|---------|-------|--------|------|
| Body | Montserrat | — | 400 |
| Заголовок header | Montserrat | 22px | 800 |
| Підзаголовок header | Montserrat | 13px | 400 |
| Домен у header | Montserrat | 14px | 600 |
| ROOT node | Montserrat | 16px | 700 |
| Section node | Montserrat | 13px | 600 |
| URL у node | Montserrat | 10–11px | 400 |
| Service/breketi item | Montserrat | 11–11.5px | 500 |
| Групові лейбли (ЗА МАТЕРІАЛОМ) | Montserrat | 10px | 700, uppercase |
| Таблиця th | Montserrat | 11px | 700, uppercase |
| Таблиця td | Montserrat | 12px | 400 |
| URL у таблиці | Courier New | 11.5px | monospace |
| Doc footer | Montserrat | 11px | 400 |

Google Fonts:
```
https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap
```

### Кольори

| Токен | HEX | Використання |
|-------|-----|--------------|
| `bg-page` | `#f5f7fa` | Фон body |
| `text-primary` | `#1a1a2e` | Основний текст |
| `navy` | `#1a3a5c` | Header, page nodes, badges med |
| `navy-dark` | `#0f2540` | Градієнт header/page |
| `brand-orange` | `#e8910a` | ROOT, logo, priority high |
| `brand-orange-dark` | `#d4820a` | Градієнт ROOT |
| `anchor-bg` | `#e8f4fd` | Фон anchor nodes |
| `anchor-border` | `#90caf9` | Рамка anchor (2px solid) |
| `service-bg` | `#fff8f0` | Підрозділи послуг/контактів |
| `service-border` | `#f5c98a` | Рамка service (1.5px solid) |
| `service-text` | `#7a4a00` | Текст service nodes |
| `breketi-bg` | `#f0f4ff` | Підрозділи брекетів |
| `breketi-border` | `#a0b4e0` | Рамка breketi (1.5px solid) |
| `line-main` | `#ddd` | Вертикальні/горизонтальні з'єднувачі (2px) |
| `line-sub` | `#eee` | subsect-vline (2px) |
| `card-bg` | `#ffffff` | tree-wrapper |
| `footer-section-bg` | `#f9fafb` | Блоки таблиці/контактів |
| `border-ui` | `#e0e4ea` | Рамки footer-section (1.5px) |
| `url-link` | `#0066cc` | URL у таблиці |
| `muted` | `#888`, `#aaa`, `#555` | Другорядний текст |

### Тіні та радіуси

| Елемент | box-shadow | border-radius |
|---------|------------|---------------|
| `.header` | `0 8px 32px rgba(26,58,92,0.18)` | 16px |
| `.tree-wrapper` | `0 4px 20px rgba(0,0,0,0.06)` | 16px |
| `.node-root` | `0 4px 16px rgba(232,145,10,0.35)` | 12px |
| `.node--page` | `0 4px 14px rgba(26,58,92,0.2)` | 10px |
| `.node-service` | — | 8px |
| `.node-breketi-item` | — | 8px |
| `.footer-section` | — | 12px |
| `.ext-card` | — | 8px |
| `.priority` | — | 10px |
| `.node-badge` (ROOT) | — | 20px pill |

### Типи вузлів (node modifiers)

```
.node-root          → помаранчевий градієнт, badge ROOT, пріоритет high
.node--anchor       → блакитний фон + рамка 2px #90caf9
.node--page         → navy градієнт + біла рамка 2px, тінь
.node-service       → персиковий фон, рамка 1.5px #f5c98a
.node-breketi-item  → синьо-сірий фон, рамка 1.5px #a0b4e0
```

### Легенда (4 типи)

| Колір dot | Значення |
|-----------|----------|
| `#e8910a` | Головна (1.0) |
| `#1a3a5c` | Окрема сторінка (0.8) |
| `#90caf9` | Анкорна секція |
| `#f5c98a` | Підрозділ / послуга |

### Priority badges

```
.priority--high  → bg #e8910a, text #fff  (1.0)
.priority--med   → bg #1a3a5c, text #fff  (0.8)
.priority--low   → bg #90caf9, text #1a3a5c  (0.6–0.7)
```

### Теги в таблиці URL

```
.tag--page   → bg #e3f2fd, color #1565c0
.tag--anchor → bg #e8f5e9, color #2e7d32
.tag--ext    → bg #fce4ec, color #c62828
```

### Progress bar пріоритету

```
.bar-wrap  → 80×6px, bg #eee, radius 4px
.bar-fill  → bg #e8910a, width = priority×100% (1.0→100%, 0.8→80%, 0.6→60%, 0.7→70%)
```

---

## Схема з'єднань (connectors)

```
                    [node-root]
                         │
                    .vline-down (40px, 2px, #ddd)
                         │
    ─────────────────────┼─────────────────────  ← hline absolute, 2px #ddd
         │               │               │
    .child-vline    .child-vline    .child-vline   (36px each)
         │               │               │
   [node-section]  [node-section]  [node-section]
         │               │               │
   .subsect-vline  .subsect-vline  .subsect-vline  (28px, #eee)
         │               │               │
   [node-service]  [node-service]  [node-breketi-item]
         │               │               │
        ...             ...             ...
```

**Layout children row:**
- `display: flex; justify-content: space-between`
- `.child-col { flex: 1; padding: 0 16px }` — колонка послуг `flex: 1.2`
- Всі колонки: `flex-direction: column; align-items: center`

**Header structure:**
```
.header (flex, space-between)
├── .header-left (flex, gap 20px)
│   ├── .logo-circle (60×60, #e8910a, emoji 🦷)
│   └── .header-title (h1 + p)
└── .header-meta (domain + date + version)
```

**Footer blocks:**
1. `.footer-section` — таблиця URL (6 колонок)
2. `.footer-section` — `.ext-grid` (3 колонки × 2 ряди)
3. `.doc-footer` — статистика (flex, space-between)

---

## Workflow: створити / оновити карту

### Крок 1 — Зібрати структуру

```
□ Перелічити всі URL (сторінки + анкори)
□ Для кожного анкора — підрозділи (контентні блоки, не навігація)
□ Пріоритети та changefreq
□ Зовнішні контакти (не в XML)
□ Погодити з замовником ПЕРЕД версткою сайту
```

### Крок 2 — Оновити `sitemap-visual.html`

```
□ Версія + дата в header-meta
□ Домен у всіх URL
□ Дерево: 4 колонки під ROOT
□ Таблиця URL синхронна з деревом
□ doc-footer: «Всього URL: N · Сторінок: X · Анкорів: Y»
```

### Крок 3 — Синхронізувати `sitemap.xml`

Кожен `<url>` з таблиці HTML → запис у XML з `<loc>`, `<lastmod>`, `<changefreq>`, `<priority>`.

### Крок 4 — Згенерувати PDF

Chrome headless (див. команду вище). Перевірити візуально 2 сторінки PDF.

### Крок 5 — Перевірити сайт

```
□ id="about" | id="services1" | id="contacts1" на головній
□ breketi/index.html — 5 підрозділів у правильному порядку
□ Навігація header/mobile → ті самі анкори
□ Контакти: телефон, адреса, графік, кнопка дзвінка, карта (без форми, якщо не в карті)
□ Django: /sitemap.xml → 200, містить / і /breketi/
□ robots.txt → Sitemap URL
```

### Крок 6 — Чеклист відповідності

| Перевірка | HTML карта | Сайт |
|-----------|------------|------|
| Кількість URL | 5 | 5 |
| Послуги | 5 шт., порядок | `services__grid--five` |
| About pillars | 2 | `about__pillars` 2 картки |
| Breketi назва | Брекет-система | title, h1, nav |
| Контакти | Подзвонити | `tel:` + CTA кнопка |

---

## Шаблон нового вузла

### Anchor section з підрозділами

```html
<div class="child-col" style="flex:1;">
  <div class="child-vline"></div>
  <div class="node-section node--anchor">
    <span class="node-icon">👤</span>
    Назва секції
    <div class="node-url">#anchor-id</div>
    <span class="priority priority--low">0.6</span>
  </div>
  <div class="subsect-vline"></div>
  <div class="node-service">Підрозділ 1</div>
  <div class="node-service">Підрозділ 2</div>
</div>
```

### Окрема сторінка з групами

```html
<div style="font-size:10px; font-weight:700; color:#888; text-transform:uppercase; letter-spacing:0.5px; margin-bottom:6px;">ГРУПА</div>
<div class="node-breketi-item">Елемент</div>
```

---

## Django: що реалізувати за картою

```python
# backend/src/core/sitemaps.py
class StaticViewSitemap(Sitemap):
    def items(self):
        return ['core:home', 'content:breketi']  # ТІЛЬКИ реальні views

    def priority(self, item):
        return 1.0 if item == 'core:home' else 0.8
```

**Моделі CMS** (за підрозділами карти):
- `Service` — 5 послуг (order field для порядку)
- `AboutPillar` — 2 картки
- `BracketType` — 5 типів брекетів (group: material / mounting)
- `SiteSettings` — телефон, адреса, графік, соцмережі

**Не створювати** окремі URL/views для anchor-секцій — вони секції на `HomeView`.

---

## Антипатерни

- ❌ Копіювати всі послуги з live-сайту без затвердження карти
- ❌ Додавати форму запису, якщо в карті «Подзвонити»
- ❌ Змінювати тільки PDF без HTML
- ❌ Використовувати `!important` у CSS карти
- ❌ Плутати SEO sitemap (XML) з візуальним документом (HTML/PDF)
- ❌ Додавати anchor URL у Django Sitemap без SEO-обґрунтування
- ❌ Змішувати шрифт/кольори сайту з документом карти при оновленні специфікації

---

## Файли для читання агентом

1. `newdesign/sitemap-visual.html` — повна візуальна специфікація
2. `newdesign/sitemap.xml` — SEO
3. `newdesign/index.html` — перевірка `id` анкорів
4. `newdesign/breketi/index.html` — підрозділи брекетів
5. `backend/src/core/sitemaps.py` — production sitemap

---

## Версіонування

| Версія | Дата | Зміни |
|--------|------|-------|
| 1.0 | 17.06.2026 | Початкова карта з live-аналізу (8 послуг) |
| 1.1 | 17.06.2026 | Правки замовника: 5 послуг, 2 pillars, Подзвонити, Брекет-система |

При наступних змінах: інкрементувати версію в header, дату, перегенерувати PDF.
