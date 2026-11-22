<p align="center">
  <img src="assets/hero.webp" width="100%" alt="visual-story: объяснить сложную систему движением">
</p>

<p align="center">
  <a href="https://memory.iva-agent.com"><img alt="Живой пример" src="https://img.shields.io/badge/live_demo-memory.iva--agent.com-a4dc55?style=for-the-badge&labelColor=0e1611"></a>
  <a href="https://docs.claude.com/en/docs/agents/agent-skills"><img alt="Скилл Claude Code" src="https://img.shields.io/badge/Claude_Code-skill-D97757?style=for-the-badge&logo=claude&logoColor=white&labelColor=0e1611"></a>
  <a href="#установка"><img alt="Работает в Codex" src="https://img.shields.io/badge/Codex-ready-f2f5ee?style=for-the-badge&labelColor=0e1611"></a>
  <a href="LICENSE"><img alt="Лицензия MIT" src="https://img.shields.io/badge/license-MIT-368ad2?style=for-the-badge&labelColor=0e1611"></a>
  <a href="https://github.com/smixs/visual-story/stargazers"><img alt="Звёзды GitHub" src="https://img.shields.io/github/stars/smixs/visual-story?style=for-the-badge&logo=github&color=a4dc55&labelColor=0e1611"></a>
</p>

<p align="center">
  <b>Фильмы по сценам · интерактивные схемы · питч-деки</b><br>
  Скилл учит агента собирать их, проверять каждый кадр и выкладывать по ссылке.
</p>

<p align="center">
  <a href="#что-получается">Примеры</a> ·
  <a href="#установка">Установка</a> ·
  <a href="#что-внутри">Ранбуки</a> ·
  <a href="README.md">English</a>
</p>

<p align="center">
  <a href="https://memory.iva-agent.com"><img src="assets/scene-film.webp" width="100%" alt="Фильм, собранный по скиллу: дни сворачиваются в недели, недели в месяцы, месяцы в год"></a>
</p>

Работает в Claude Code, Codex и любом агенте, который читает `SKILL.md`. Всё внутри взято из настоящих работ: что спросить до первой строки кода, как устроить фильм, чтобы его можно было перематывать, какую кривую брать для какого движения, как записать его в MP4, и все грабли, на которые мы наступили.

## Что получается

<table>
<tr>
<td width="50%" valign="top">
<a href="https://memory.iva-agent.com"><img src="assets/full-scheme.webp" width="100%" alt="Вся схема: двенадцать сцен рядами и QR-код"></a>
<h3>Фильм по сценам</h3>
Один большой холст, камера летает между сценами, одна подпись на каждый шаг, «вся схема» с QR-кодом. <a href="https://memory.iva-agent.com">Смотреть →</a>
</td>
<td width="50%" valign="top">
<img src="assets/process-film.webp" width="100%" alt="Фильм по процессу: черновик проходит проверки, критика и порог оценки">
<h3>Фильм по процессу</h3>
Дорожки, шлюзы и токены идут по настоящему конвейеру. Записан в MP4 кадр за кадром. Работа для клиента, имена убраны.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://df.majento.ai/pitch/"><img src="assets/pitch-deck.webp" width="100%" alt="Питч-дека: анимированные слайды и переходы шторкой"></a>
<h3>Питч-дека</h3>
Слайды собираются сами, переходы шторкой, сверху и кругом, рядом статичный PDF. <a href="https://df.majento.ai/pitch/">Открыть деку →</a>
</td>
<td width="50%" valign="top">
<a href="https://df.majento.ai/"><img src="assets/system-map.webp" width="100%" alt="Интерактивная схема фабрики агентов"></a>
<h3>Интерактивная схема</h3>
Издалека видна вся картина, вблизи проступают детали, по клику открывается окно, разделы 1–9 ведут экскурсией. <a href="https://df.majento.ai/">Открыть схему →</a>
</td>
</tr>
</table>

**И на телефоне.** Три раскладки вместо одной, ужатой медиазапросами. Стоя — окно кадра и подпись под ним, лёжа — холст на весь экран и пульт поверх.

<p align="center">
  <img src="assets/phones.webp" width="100%" alt="Тот же фильм на телефоне стоя и лёжа">
</p>

## Как агент работает по скиллу

<p align="center">
  <img src="assets/steps.webp" width="100%" alt="Вопросы, сценарий, проба, порции, выкладка">
</p>

1. **Вопросы.** Одной пачкой: как будут показывать, стиль, язык, данные.
2. **Сценарий.** Сцены или слайды таблицей; агент ждёт вашего «да».
3. **Проба.** Одна сцена или слайд до конца, показ кадрами.
4. **Порции.** Остальное по две-три, каждую показывает.
5. **Выкладка.** Навигация, раскладки для телефона, ссылка, QR, PDF или видео.

Сам скилл на английском. Агент читает его и отвечает на вашем языке.

## Что внутри

| Ранбук | О чём |
|---|---|
| [`motion-film.md`](references/motion-film.md) | сцена как функция времени, камера, кривые и тайминги, подписи, «вся схема», фильмы по процессу |
| [`scheme.md`](references/scheme.md) | данные интерактивной схемы, камера, смысловое приближение, всплывающие окна, проверка читаемости |
| [`deck.md`](references/deck.md) | слайды на таймлайнах GSAP, переходы wipe/drop/iris, подгонка заголовков, PDF |
| [`video-export.md`](references/video-export.md) | запись в MP4 кадр за кадром, форматы, звук, превью |
| [`responsive.md`](references/responsive.md) | телефон стоя, лёжа и планшет для холста 16:9 |
| [`publish.md`](references/publish.md) | Cloudflare Pages, свой поддомен, QR, который читается |
| [`qa.md`](references/qa.md) | любой кадр по адресу, листы кадров, чек-лист кадра |
| [`taste.md`](references/taste.md) | правила вкуса: цвет, шрифт, движение, текст на холсте |
| [`examples.md`](references/examples.md) | эталоны выше и что брать из каждого |

Каждый ранбук заканчивается таблицей граблей: симптом, причина, правильный шаг.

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
git clone https://github.com/smixs/visual-story.git ~/.claude/skills/visual-story
```

## Как просить

```text
Сделай анимацию, как наш бот поддержки разбирает сообщение. Покажу на вебинаре, кликать буду сам.
Сделай из этой анимации видео 1080p для YouTube.
Питч-дека на 10 слайдов в нашем стиле, с крутыми переходами и PDF для рассылки.
Сделай, чтобы фильм нормально смотрелся с телефона.
```

## Правила, по которым он работает

- Образ крупно, код мелко.
- Одна подпись на шаг, в одну строку.
- Движение объясняет перемену, иначе его нет.
- У каждого числа есть существительное: не «8 карточек», а «до 8 карточек с новыми фактами за один вызов модели».
- Ни одной надписи, без которой всё понятно. QR не нужно подписывать «наведи камеру».

## Ещё

[visual-skills](https://github.com/smixs/visual-skills): ИИ-режиссёр для промптов видео и картинок.

<p align="center">
  <sub><a href="LICENSE">MIT</a> · автор <a href="https://github.com/smixs">Serge Shima</a></sub>
</p>
