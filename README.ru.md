<p align="center">
  <img src="assets/hero-ru.webp" width="100%" alt="Visual Story: агент превращает сложную идею в моушн-фильм, презентацию или живую карту">
</p>

<p align="center">
  <a href="#установка"><img alt="Скилл Claude Code" src="https://img.shields.io/badge/Claude_Code-skill-FF1E9A?style=for-the-badge&labelColor=0B0A0F"></a>
  <a href="#установка"><img alt="Работает в Codex" src="https://img.shields.io/badge/Codex-ready-C6FF33?style=for-the-badge&labelColor=0B0A0F"></a>
  <a href="https://memory.iva-agent.com"><img alt="Живой пример" src="https://img.shields.io/badge/live_demo-memory.iva--agent.com-7D39EB?style=for-the-badge&labelColor=0B0A0F"></a>
  <a href="LICENSE"><img alt="Лицензия CC BY 4.0" src="https://img.shields.io/badge/license-CC_BY_4.0-00E5FF?style=for-the-badge&labelColor=0B0A0F"></a>
</p>

<h3 align="center">Агент превращает сложную идею в моушн-фильм, презентацию или живую карту.<br>Проверяет каждый кадр. Отдаёт ссылкой.</h3>

<p align="center">
  <a href="#галерея"><b>Галерея</b></a> ·
  <a href="#три-скилла-один-конвейер"><b>Три скилла</b></a> ·
  <a href="#как-агент-работает"><b>Как работает</b></a> ·
  <a href="#установка"><b>Установка</b></a> ·
  <a href="#что-внутри"><b>Ранбуки</b></a> ·
  <a href="README.md"><b>English</b></a>
</p>

## Галерея

Настоящие результаты, не макеты. Каждый собрал агент по этому скиллу.

<table>
<tr>
<td colspan="2" valign="top"><a href="https://cgrowth.majento.ai"><img src="assets/gallery-07-world-flight.webp" width="100%" alt="Полёт по 3D-миру: камера летит через нарисованный мир и останавливается там, где говорит спикер"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://memory.iva-agent.com"><img src="assets/gallery-01-motion-film.webp" width="100%" alt="Моушн-фильм: один холст, летающая камера, одна подпись на шаг"></a></td>
<td width="50%" valign="top"><img src="assets/gallery-02-process-film.webp" width="100%" alt="Фильм по процессу: дорожки и токены идут по настоящему конвейеру"></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="assets/gallery-03-pitch-deck.webp" width="100%" alt="Питч-дек: слайды собираются сами, есть выгрузка в PDF"></td>
<td width="50%" valign="top"><a href="https://visual.majento.ai"><img src="assets/gallery-04-live-keynote.webp" width="100%" alt="Живой доклад: 13 слайдов вебинара на живом HTML"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="assets/gallery-05-system-map.webp" width="100%" alt="Карта системы: вся картина издалека, детали при приближении, туры по разделам"></td>
<td width="50%" valign="top"><img src="assets/gallery-06-phones.webp" width="100%" alt="Тот же фильм на телефоне стоя и лёжа"></td>
</tr>
</table>

<p align="center">
  <b>Открыть вживую:</b> <a href="https://cgrowth.majento.ai">полёт по 3D-миру</a> · <a href="https://memory.iva-agent.com">моушн-фильм</a> · <a href="https://visual.majento.ai">доклад</a><br>
  <sub>Скролл-истории, шестой формат, собираются по <a href="visual-story/references/scroll-story.md"><code>scroll-story.md</code></a>.</sub>
</p>

## Три скилла, один конвейер

<p align="center">
  <img src="assets/three-skills-ru.webp" width="100%" alt="Три скилла, один конвейер: creative-director находит идею, visual-skills ставит кадры, visual-story собирает фильм">
</p>

Каждый скилл работает сам по себе. В связке они ведут бриф до готового фильма.

| Шаг | Скилл | Что делает | Что сказать агенту |
|---|---|---|---|
| **01 Идея** | [creative-director](https://github.com/smixs/creative-director-skill) | Находит неожиданный ход: 20 методов, 571 кейс-победитель, честная оценка | *«Найди три идеи для фильма про наш онбординг»* |
| **02 Кадры** | [visual-skills](https://github.com/smixs/visual-skills) | Пишет промпты для картинок и видео, как арт-директор и режиссёр | *«Напиши промпты картинок для главных кадров идеи №2»* |
| **03 История** | **visual-story** (вы здесь) | Собирает моушн-фильм, деку или живую карту, проверяет покадрово, отдаёт ссылкой | *«Сделай из этого фильм на 60 секунд и пришли ссылку»* |

Поставить все три:

```bash
npx skills add smixs/creative-director-skill
npx skills add smixs/visual-skills
npx skills add smixs/visual-story
```

Дальше хватит одного брифа, агент сам передаст работу по цепочке:

> Через **creative-director** найди идею для фильма на 60 секунд о том, как устроена наша память. Самую сильную отдай в **visual-skills** и напиши промпты картинок для опорных кадров. Потом через **visual-story** собери моушн-фильм, проверь каждый кадр и пришли ссылку.

## Как агент работает

<p align="center">
  <img src="assets/steps-ru.webp" width="100%" alt="Запрос, сценарий, пилот, партии, выпуск">
</p>

1. **Запрос.** Агент проверяет окружение, фиксирует главный тезис, арку, кривую эмоций и визуальный отпечаток.
2. **Сценарий.** Таблица сцен, слайдов или шагов скролла с заголовками-утверждениями. Агент ждёт вашего «да».
3. **Пилот.** Один главный кадр или слайд целиком, сразу на показ. Правка на этом шаге стоит дёшево.
4. **Партии.** Остальное по две-три сцены, растр и вектор в одной палитре.
5. **Выпуск.** `story-lint.py`, `pack-assets.py` и съёмка кадров в `agent-browser` на десктопе, телефоне и в `?print=1`. Затем живая ссылка, MP4 или PDF.

Сам скилл написан на английском. Агент читает его и отвечает на вашем языке.

## Чем он отличается

- **Шесть форматов, один роутер.** `world` (один 3D-мир вместо слайдов, с готовым движком), `motion-film`, `scheme`, `deck`, `keynote` (движок доклада на проекторе со стартовым шаблоном) и `scroll-story` (четыре и больше чередующихся пространственных паттерна).
- **Драматургия до вёрстки** ([`dramaturgy.md`](visual-story/references/dramaturgy.md)). Тезис «Лук и стрела», тест Синатры, арка Sparkline или Kishotenketsu, заголовки-утверждения, один пик на кривой эмоций и 6-осевой Fingerprint Gate, чтобы результат не был похож на очередной тёмный AI-шаблон.
- **Растр и вектор вместе** ([`hybrid-media.md`](visual-story/references/hybrid-media.md)). Вырезки-персонажи в RGBA поверх SVG и GSAP, параллакс от 3 до 6 слоёв, WebP-петли со статичным кадром для печати и промпт из 5 слотов с вашей hex-палитрой.
- **Рулетка стилей** ([`style-synthesis.md`](visual-story/references/style-synthesis.md) и [`style-roulette.py`](visual-story/scripts/style-roulette.py)). Криптографический выбор материала, грамматики студии и энергии цвета, чтобы агент ушёл от своего привычного вида. Дальше `картинка стиля → картинка-макет → живой HTML`.
- **Строгие проверки** ([`visual-story/scripts/`](visual-story/scripts/)). `story-lint.py` ловит оговорки, точки в заголовках, запрещённые шрифты и CSS, голые числа и перегрузку словами. `pack-assets.py` ловит фальшивую прозрачность и тяжёлые для GPU картинки раньше, чем упадёт iPhone Safari.

## Что внутри

Скилл лежит в [`visual-story/`](visual-story/). Точка входа: тонкий роутер [`visual-story/SKILL.md`](visual-story/SKILL.md), он отправляет агента в нужный ранбук:

| Ранбук / скрипт | О чём |
|---|---|
| [`runtime-setup.md`](visual-story/references/runtime-setup.md) | префлайт: Python 3, `agent-browser`, `cwebp`/Pillow, `ffmpeg`, генератор картинок |
| [`dramaturgy.md`](visual-story/references/dramaturgy.md) | тезис «Лук и стрела», тест Синатры, Sparkline или Kishotenketsu, горизонтальная логика, кривая эмоций, Fingerprint Gate |
| [`taste.md`](visual-story/references/taste.md) | ранний пилот, рамка героя 80%×65%, 8 архетипов композиции, 6-строчная спецификация движения, запреты с TWI «Почему» |
| [`hybrid-media.md`](visual-story/references/hybrid-media.md) | 3-уровневый резолвер растра, промпт из 5 слотов с hex-палитрой, 4 паттерна гибридной композиции |
| [`style-synthesis.md`](visual-story/references/style-synthesis.md) | рулетка стилей, съём ДНК с одного, двух или трёх референсов и конвейер `Картинка стиля -> Картинка-макет -> Код` |
| [`style-roulette.py`](visual-story/scripts/style-roulette.py) | криптографический генератор визуальных стилей: 3 оси или `--deep` на 5 осей с WCAG hex-токенами |
| [`motion-film.md`](visual-story/references/motion-film.md) | сцены как функция времени, темп 2,2 слова в секунду, бюджет 20/15/45/20%, единый объект сцены, камера, подписи, вся схема |
| [`scheme.md`](visual-story/references/scheme.md) | данные интерактивной схемы, камера, смысловой зум, всплывающие окна, проверка читаемости |
| [`deck.md`](visual-story/references/deck.md) | таймлайны GSAP, переходы wipe/drop/iris, автоподгонка заголовков, растровый PDF |
| [`keynote.md`](visual-story/references/keynote.md) | доклад на проекторе и движок [`keynote/`](visual-story/keynote/), скрипты и спеки приёмки |
| [`world.md`](visual-story/references/world.md) + [`world/`](visual-story/world/) | полёт камеры по одному 3D-миру с остановками под речь: движок на three.js, главы догружаются по дороге, персонажи на суставах, проверки рывков, слабой сети и касаний |
| [`scroll-story.md`](visual-story/references/scroll-story.md) | скролл-истории, от 4 пространственных паттернов, выживаемость статичного кадра, dense-GOP видео |
| [`responsive.md`](visual-story/references/responsive.md) | телефон стоя и лёжа, планшет, защита iPhone Safari 3× от краша GPU |
| [`video-export.md`](visual-story/references/video-export.md) | покадровый MP4, dense-GOP для перемотки, звук, анимированный WebP |
| [`publish.md`](visual-story/references/publish.md) | Cloudflare Pages, поддомены, сброс кеша, читаемые QR-коды |
| [`qa.md`](visual-story/references/qa.md) | `story-lint.py`, `pack-assets.py`, покадровая съёмка в `agent-browser`, контактные листы |
| [`examples.md`](visual-story/references/examples.md) | готовые каркасы и рецепты |
| [`story-lint.py`](visual-story/scripts/story-lint.py) | линтер текстов, типографики, CSS, метрик и лимитов слов |
| [`pack-assets.py`](visual-story/scripts/pack-assets.py) | проверка прозрачности RGBA и фальшивой шахматки, контроль мегапикселей, упаковка в WebP |

## Установка

```bash
npx skills add smixs/visual-story        # спросит, куда ставить
npx skills add smixs/visual-story -g     # глобально, для всех проектов
```

Плагином Claude Code:

```bash
/plugin marketplace add smixs/visual-story
/plugin install visual-story@visual-story
```

Или руками:

```bash
git clone https://github.com/smixs/visual-story.git /tmp/visual-story
cp -R /tmp/visual-story/visual-story ~/.claude/skills/visual-story
```

Работает в Claude Code, Codex и любом агенте, который читает `SKILL.md`.

## Как просить

```text
Сделай анимацию, как наш бот поддержки разбирает сообщение. Покажу на вебинаре, кликать буду сам.
Собери питч-деку на 10 слайдов в нашем стиле с гибридными иллюстрациями, переходами и PDF.
Сделай скролл-историю про то, как наш edge-кеш снизил p99 с 420 мс до 38 мс.
Запиши эту анимацию в 1080p MP4 для YouTube и проверь на iPhone Safari.
```

## Лицензия

[CC BY 4.0](LICENSE). Указание авторства обязательно, подробности в [NOTICE](NOTICE).

<p align="center">
  <sub>Автор <a href="https://github.com/smixs">Serge Shima</a> · <a href="https://github.com/smixs/creative-director-skill">creative-director</a> · <a href="https://github.com/smixs/visual-skills">visual-skills</a> · visual-story</sub>
</p>
