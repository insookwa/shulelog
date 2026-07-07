# ShuleLog

QR-card school attendance SaaS by **Niktec Automations** — gate entry/exit with parent SMS,
kitchen meal tracking, and per-lesson class attendance, scanned with phones and a gate kiosk.

Stack: Django 5 · MySQL · Redis · Celery · Africa's Talking · Bootstrap-free custom UI.

## Local dev
```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt      # mysqlclient optional locally (dev uses SQLite)
python manage.py migrate
python manage.py seed_platform
python manage.py runserver
```
Logins after seeding: `superadmin / shulelog@2026`, `demoadmin / demo@2026` (both forced to change password).

## Apps (build phases)
| Phase | App | Status |
|---|---|---|
| 1 | core, accounts, schools — tenancy, roles, dashboards | ✅ this scaffold |
| 2 | students, cards — registration, QR, PDF card sheets | next |
| 3 | gate — kiosk display, entry/exit, parent SMS | |
| 4 | meals — duty scan, one-meal-per-type constraint | |
| 5 | attendance — lesson sessions | |
| 6 | reports, PWA, billing | |

Deployment: see `DEPLOY.md` (server1, port 8007).
