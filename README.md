<h1 align="center"><img src="./banner.png" width="100%" alt="Vyacheslav Slobodin"></h1>
<p align="center"><strong>Python &amp; Go · Backend development · Abuse detection</strong></p>
<p align="center"><a href="https://github.com/Samuraiprm/ADR-P">ADR-P</a> &nbsp; / &nbsp; <a href="https://github.com/Samuraiprm/in-memory-kv-storage">KV Storage</a> &nbsp; / &nbsp; <a href="https://github.com/Samuraiprm/url-shortener">URL Shortener</a></p>

I build backend services in Python and Go. My personal projects explore event processing, in-memory storage and API design.

## Tech stack

<p align="center">
  <img src="./stack-1.svg" width="344" alt="Backend — Python, Go, FastAPI, Django">
  <img src="./stack-2.svg" width="344" alt="Databases — PostgreSQL, Redis, MySQL">
  <br>
  <img src="./stack-3.svg" width="344" alt="AI / ML — pandas, scikit-learn, Ollama">
  <img src="./stack-4.svg" width="344" alt="DevOps — Docker, Linux, Prometheus, Grafana">
</p>

## Featured project

### [ADR-P · Abuse Detection & Response Platform](https://github.com/Samuraiprm/ADR-P)

How does a suspicious event turn into a decision? A Go service accepts webhook events and sends them to Redis Streams. A Python worker evaluates rules and scores anomalies with Isolation Forest. It stores the verdict in PostgreSQL and publishes it for a separate response service.

[Follow an event through the Python worker](https://github.com/Samuraiprm/ADR-P/blob/master/detection/consumer.py) · [Explore the Docker Compose setup](https://github.com/Samuraiprm/ADR-P/blob/master/docker-compose.yml)

## More backend projects

| Project | What I built | Start with |
| --- | --- | --- |
| [In-Memory KV Storage](https://github.com/Samuraiprm/in-memory-kv-storage) | A Go TCP server that speaks Redis RESP and supports key expiration and pub/sub. | [Command handling](https://github.com/Samuraiprm/in-memory-kv-storage/blob/main/internal/server/server.go) |
| [URL Shortener](https://github.com/Samuraiprm/url-shortener) | A Go service that creates short links, caches redirects in Redis and records clicks in PostgreSQL. | [Link resolution](https://github.com/Samuraiprm/url-shortener/blob/main/internal/service/url_service.go) |

## Project statistics

<p align="center">
  <img src="./statistics.svg" width="344" alt="Public repositories, project commits, languages, source lines, files and size">
  <img src="./languages.svg" width="344" alt="Language distribution by source bytes">
</p>

<details>
<summary>How the numbers are calculated</summary>

[The daily script](./stats.py) counts public projects I own, excluding forks and this profile. Project commits include all authors on each default branch. File counts, physical lines (including comments and blank lines) and byte shares use recognized source files from the latest snapshots. HTML and CSS are included. For notebooks, only code cells count. Data files, documentation and common build and dependency directories are excluded.

</details>

<p align="center">
  <img src="./terminal.svg" width="694" alt="ADR-P detects abuse with Python and Go. KV Storage serves Redis commands over TCP. URL Shortener caches links and tracks clicks.">
</p>

## What I’m exploring

- **Reliable event processing** — how to retry a failed operation without acting twice on the same event.
- **Local AI** — running language models with Ollama and LM Studio for document analysis and automation.

<details>
<summary><strong>Обо мне и проектах на русском</strong></summary>

Я Вячеслав Слободин. В личных проектах пишу бэкенд на Python и Go, изучаю обработку событий, хранение данных в памяти и проектирование API.

- **[ADR-P](https://github.com/Samuraiprm/ADR-P)** — мой основной проект. Сервис принимает события, проверяет их по правилам, оценивает аномалии с помощью Isolation Forest и передаёт решение сервису реагирования.
- **[KV Storage](https://github.com/Samuraiprm/in-memory-kv-storage)** — хранилище в оперативной памяти. На нём я изучаю сетевые протоколы, конкурентный доступ и восстановление данных после перезапуска.
- **[URL Shortener](https://github.com/Samuraiprm/url-shortener)** — сервис коротких ссылок с кешированием переходов в Redis и статистикой в PostgreSQL.

Сейчас разбираюсь, как повторно обрабатывать события после сбоев без дублирования действий. Ещё экспериментирую с локальными языковыми моделями для анализа документов и автоматизации.

</details>
