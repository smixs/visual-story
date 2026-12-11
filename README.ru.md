<p align="center">
  <img src="assets/hero.webp" width="100%" alt="visual-story: объяснить сложную систему движением">
</p>

<p align="center">
  <a href="https://memory.iva-agent.com"><img alt="Живой пример" src="https://img.shields.io/badge/live_demo-memory.iva--agent.com-a4dc55?style=for-the-badge&labelColor=0e1611"></a>
  <a href="https://docs.claude.com/en/docs/agents/agent-skills"><img alt="Скилл Claude Code" src="https://img.shields.io/badge/Claude_Code-skill-D97757?style=for-the-badge&logo=claude&logoColor=white&labelColor=0e1611"></a>
  <a href="#установка"><img alt="Работает в Codex" src="https://img.shields.io/badge/Codex-ready-f2f5ee?style=for-the-badge&labelColor=0e1611"></a>
  <a href="LICENSE"><img alt="Лицензия CC BY 4.0" src="https://img.shields.io/badge/license-CC_BY_4.0-368ad2?style=for-the-badge&labelColor=0e1611"></a>
</p>

<p align="center">
  <b>Моушен-фильмы · интерактивные схемы · питч-деки · доклады на проекторе · скролл-истории</b><br>
  Скилл визуального сторителлинга, который учит агента драматургии, гибридной растрово-векторной анимации, детерминированному линтингу и покадровой проверке.
</p>

<p align="center">
  <a href="#что-получается">Форматы</a> ·
  <a href="#ключевые-возможности">Возможности</a> ·
  <a href="#установка">Установка</a> ·
  <a href="#что-внутри">Ранбуки</a> ·
  <a href="README.md">English</a>
</p>

<p align="center">
  <a href="https://memory.iva-agent.com"><img src="assets/scene-film.webp" width="100%" alt="Фильм, собранный по скиллу: дни сворачиваются в недели, недели в месяцы, месяцы в год"></a>
</p>

Работает в Claude Code, Codex и любом агенте, который читает `SKILL.md`. Внутри — опыт реальных производств: драматургия до вёрстки, чистая функция времени для перемотки и экспорта, сочетание растровых вырезок и параллакс-слоёв с чётким SVG/GSAP, защита iPhone Safari 3× от вылетов по памяти GPU, автоматический линтер текстов и альфа-канала.

## Ключевые возможности

- **Пять форматов:** `motion-film`, `scheme`, `deck`, `keynote` (движок живого доклада на проекторе + стартовый шаблон) и `scroll-story` (скроллителлинг с 4+ чередующимися паттернами).
- **Драматургия и анти-клон гейт (`dramaturgy.md`):** тезис «Лук и стрела», тест Синатры, выбор арки Sparkline или Kishotenketsu без выдуманной драмы, горизонтальная логика заголовков-утверждений, 4 атрибута метрик, кривая эмоций с одним пиком и 6-осевой Fingerprint Gate против шаблонных тёмно-фиолетовых AI-страниц.
- **Гибридный пайплайн Растр + Вектор + Процедурный моушен + Растровые петли (`hybrid-media.md`):** 3-уровневый резолвер генерации, 5-слотовый промпт с фиксацией hex-палитры под CSS, RGBA-актёры поверх SVG/GSAP, многослойный параллакс (3–6 слоёв), анимированные WebP/GIF/спрайт-узлы с заморозкой первого кадра для печати и полнослайдовые инфографики.
- **Рулетка стилей и конвейер через картинку (`style-synthesis.md` + `scripts/style-roulette.py`):** криптографический синтез современного стиля на 3 осях (`Современный крафт/3D × Грамматика дизайн-студий 2026 × Энергия цвета`, исторический архив под `--vintage`) плюс режим `--deep` на 5 визуальных осях без шрифта, измеримый съём стиля с 1–3 картинок-референсов и конвейер `Концепт-картинка стиля -> Картинка-макет носителя -> Живая HTML/SVG/GSAP-вёрстка`.
- **Детерминированные скрипты (`visual-story/scripts/`):**
  - `style-roulette.py` — криптографический генератор визуальных миров (3 оси по умолчанию, `--deep` на 5 осей с проверкой контраста WCAG, `--flat`, `--from-file`) против шаблонного AI-пластика.
  - `story-lint.py` — быстрый линтер на stdlib: ловит оговорки и хеджирование (RU/EN), точки в заголовках, мусорные подписи под QR, запрещённый шрифт `Unbounded`, `transition: all`, цветные полоски `border-left`, числа без существительных и перегрузку словами по режимам.
  - `pack-assets.py` — проверка настоящего альфа-канала (ловит фейковую шахматку и сплошной фон), контроль бюджета декодированных мегапикселей для мобильного Safari 3× и упаковка в WebP.

## Что получается

<table>
<tr>
<td width="50%" valign="top">
<a href="https://memory.iva-agent.com"><img src="assets/full-scheme.webp" width="100%" alt="Вся схема: двенадцать сцен рядами и QR-код"></a>
<h3>Моушен-фильм</h3>
Один большой холст, камера летает между сценами, одна подпись на каждый шаг, «вся схема» с QR-кодом. <a href="https://memory.iva-agent.com">Смотреть →</a>
</td>
<td width="50%" valign="top">
<img src="assets/process-film.webp" width="100%" alt="Фильм по процессу: черновик проходит проверки, критика и порог оценки">
<h3>Фильм по процессу</h3>
Дорожки, шлюзы и токены идут по настоящему конвейеру. Записан в MP4 кадр за кадром. Имена клиентов убраны.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="assets/pitch-deck.webp" width="100%" alt="Питч-дека: анимированные слайды и переходы шторкой">
<h3>Питч-дека и живой доклад</h3>
Слайды собираются сами, переходы шторкой/кругом, статичный растровый PDF, а также проекторный движок для больших залов.
</td>
<td width="50%" valign="top">
<img src="assets/system-map.webp" width="100%" alt="Интерактивная схема системы">
<h3>Интерактивная схема и скролл-история</h3>
Вся картина издалека, детали при смысловом зуме, всплывающие окна, тур 1–9 — или непрерывная скролл-история.
</td>
</tr>
</table>

**И на телефоне.** Три раскладки вместо одной сжатой медиазапросами плюс защита iPhone Safari 3× от вылета вкладки по GPU-памяти (`display: none` для неактивных слайдов и сенсорный режим `lite`).

<p align="center">
  <img src="assets/phones.webp" width="100%" alt="Тот же фильм на телефоне стоя и лёжа">
</p>

## Как агент работает по скиллу

<p align="center">
  <img src="assets/steps.webp" width="100%" alt="Вопросы, сценарий, проба, порции, выкладка">
</p>

1. **Префлайт и драматургия.** Проверка окружения, тезис, арка, кривая эмоций и 6-осевой Fingerprint.
2. **Сценарий.** Таблица сцен/слайдов с заголовками-утверждениями; ждёт подтверждения.
3. **Ранний пилот.** Один ключевой слайд или сцена до конца — сразу на показ человеку для быстрой итерации.
4. **Порции.** Остальное по 2–3 сцены с гибридной графикой в единой палитре.
5. **Линтер, проверка и выкладка.** `story-lint.py`, `pack-assets.py`, съёмка кадров в `agent-browser` (десктоп, телефон, `?print=1`), публикация или экспорт MP4/PDF.

Сам скилл написан на английском. Агент читает его и отвечает на вашем языке.

## Что внутри

Скилл лежит в [`visual-story/`](visual-story/), а точка входа — тонкий роутер [`visual-story/SKILL.md`](visual-story/SKILL.md):

| Ранбук / Скрипт | О чём |
|---|---|
| [`runtime-setup.md`](visual-story/references/runtime-setup.md) | префлайт: Python 3, `agent-browser`, `cwebp`/Pillow, `ffmpeg`, генератор картинок |
| [`dramaturgy.md`](visual-story/references/dramaturgy.md) | тезис «Лук и стрела», тест Синатры, Sparkline vs Kishotenketsu, горизонтальная логика, кривая эмоций, Fingerprint Gate |
| [`taste.md`](visual-story/references/taste.md) | ранний пилот, рамка героя 80%×65%, 8 архетипов композиции, 6-строчная спецификация движения, запреты с TWI «Почему» |
| [`hybrid-media.md`](visual-story/references/hybrid-media.md) | 3-уровневый резолвер растра, 5-слотовый промпт с hex-локом, 4 паттерна гибридной композиции |
| [`style-synthesis.md`](visual-story/references/style-synthesis.md) | крипто-рулетка стилей, съём ДНК с 1–3 референсов и конвейер `Картинка стиля -> Картинка-макет -> Код` |
| [`style-roulette.py`](visual-story/scripts/style-roulette.py) | криптографический генератор визуальных стилей (3 оси и `--deep` 5 осей с WCAG hex-токенами) |
| [`motion-film.md`](visual-story/references/motion-film.md) | сцены как функция времени, темп 2.2 сл/с, бюджет 20/15/45/20%, единый объект сцены, камера, подписи, вся схема |
| [`scheme.md`](visual-story/references/scheme.md) | данные интерактивной схемы, камера, смысловой зум, окна, проверка читаемости |
| [`deck.md`](visual-story/references/deck.md) | таймлайны GSAP, переходы wipe/drop/iris, автоподгонка заголовков, растровый PDF |
| [`keynote.md`](visual-story/references/keynote.md) | доклад на проекторе + движок [`keynote/`](visual-story/keynote/), скрипты и спеки приёмки |
| [`scroll-story.md`](visual-story/references/scroll-story.md) | скролл-истории, 4+ пространственных паттерна, выживаемость статичного кадра, dense-GOP видео |
| [`responsive.md`](visual-story/references/responsive.md) | телефон стоя/лёжа, планшет и защита iPhone Safari 3× от краша GPU |
| [`video-export.md`](visual-story/references/video-export.md) | покадровый MP4, dense-GOP кодирование для скраббинга, звук, анимированный WebP |
| [`publish.md`](visual-story/references/publish.md) | Cloudflare Pages, поддомены, кеш-бастинг, читаемые QR-коды |
| [`qa.md`](visual-story/references/qa.md) | `story-lint.py`, `pack-assets.py`, покадровая съёмка в `agent-browser`, контактные листы |
| [`examples.md`](visual-story/references/examples.md) | готовые каркасы и рецепты |
| [`story-lint.py`](visual-story/scripts/story-lint.py) | детерминированный линтер текстов, типографики, CSS, метрик и лимитов слов |
| [`pack-assets.py`](visual-story/scripts/pack-assets.py) | проверка прозрачности RGBA и фейковой шахматки, контроль мегапикселей, конвертация в WebP |

## Установка

```bash
npx skills add smixs/visual-story        # спросит, куда ставить
npx skills add smixs/visual-story -g     # глобально, для всех проектов
```

Плагином Claude Code:

```bash
/plugin marketplace add smixs/visual-story
/plugin install visual-story@smixs
```

Или руками:

```bash
git clone https://github.com/smixs/visual-story.git /tmp/visual-story
cp -R /tmp/visual-story/visual-story ~/.claude/skills/visual-story
```

## Как просить

```text
Сделай анимацию, как наш бот поддержки разбирает сообщение. Покажу на вебинаре, кликать буду сам.
Собери питч-деку на 10 слайдов в нашем стиле с гибридными иллюстрациями, переходами и PDF.
Сделай скролл-историю про то, как наш edge-кеш снизил p99 с 420 мс до 38 мс.
Запиши эту анимацию в 1080p MP4 для YouTube и проверь на iPhone Safari.
```

## Ещё

[visual-skills](https://github.com/smixs/visual-skills): ИИ-режиссёр для промптов видео и картинок.

## Лицензия

Распространяется по лицензии [CC BY 4.0](LICENSE) (обязательно указание авторства — см. [NOTICE](NOTICE)).

<p align="center">
  <sub><a href="LICENSE">CC BY 4.0</a> · автор <a href="https://github.com/smixs">Serge Shima</a></sub>
</p>
