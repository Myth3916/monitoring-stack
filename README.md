# Monitoring Stack

Полноценный стек мониторинга для малого бизнеса: Prometheus + Grafana + Alertmanager + Blackbox Exporter + Node Exporter + MAX Bot (уведомления в мессенджер МАКС).

## Возможности

- Мониторинг доступности сайтов (HTTP/HTTPS) с алертами в МАКС
- Мониторинг сервера: CPU, RAM, Disk
- Дашборд Grafana с бизнес-метриками (статус сайтов, uptime, время ответа)
- Развёртывание одной командой: `docker compose up -d`

## Архитектура

```
[Сайты] → [Blackbox Exporter] → [Prometheus] → [Alertmanager] → [MAX Bot Bridge] → [МАКС]
[Сервер] → [Node Exporter] → [Prometheus] → [Grafana]
```

## Быстрый старт

1. Клонируй репозиторий
2. Скопируй `.env.example` в `.env` и заполни `MAX_BOT_TOKEN` и `MAX_CHAT_ID`
3. Запусти: `docker compose up -d`
4. Открой Grafana: `http://localhost:3000` (admin / пароль из `.env`)
5. Дашборд **Business Monitoring** появится автоматически

## Структура проекта

```
monitoring-stack/
├── docker-compose.yml
├── .env.example
├── prometheus/
│   ├── prometheus.yml
│   └── alerts/rules.yml
├── alertmanager/
│   └── alertmanager.yml
├── grafana/
│   ├── provisioning/
│   │   ├── datasources/datasource.yml
│   │   └── dashboards/dashboards.yml
│   └── dashboards/business-overview.json
├── max-bridge/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py
└── blackbox/
    └── blackbox.yml
```

## Алерты

- **SiteDown**: сайт недоступен более 1 минуты → алерт в МАКС
- **HighCPU**: загрузка CPU > 90% более 2 минут
- **HighDiskUsage**: занято > 85% диска более 5 минут

## Скриншоты

### Дашборд Grafana

![Дашборд Business Monitoring](screenshots/01-grafana-dashboard.png)

### Алерты в МАКС

**Боевой алерт** (сайт yandex.ru недоступен с сервера):

![Реальный алерт](screenshots/02-max-real-alert.png)

**Тестовый алерт** (проверка интеграции):

![Тестовый алерт](screenshots/03-max-test-alert.png)

## Технологии

- Prometheus 2.x
- Grafana 11.x
- Alertmanager 0.27.x
- Blackbox Exporter 0.25.x
- Node Exporter 1.8.x
- Python 3.12 (Flask) для MAX Bot Bridge

## Лицензия

MIT