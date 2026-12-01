# WareTrack API

Django REST Framework API for the IIT Bombay warehouse take-home.

## Requirements
Python 3.11+ recommended.

## Local setup (PowerShell)
```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:SQLITE_PATH="$PWD\local.sqlite3"
$env:EVAL_ADMIN_USERNAME="demo_admin"; $env:EVAL_ADMIN_PASSWORD="LocalAdminPass123!"
$env:EVAL_AUDITOR_USERNAME="demo_auditor"; $env:EVAL_AUDITOR_PASSWORD="LocalAuditorPass123!"
$env:EVAL_TECHNICIAN_USERNAME="demo_technician"; $env:EVAL_TECHNICIAN_PASSWORD="LocalTechPass123!"
python manage.py makemigrations accounts warehouse
python manage.py migrate --noinput
python manage.py seed_demo
python manage.py runserver 127.0.0.1:8000 --noreload
```
Login: `POST /api/auth/login/` with username/password. Send returned access token as `Authorization: Bearer <token>`.

## API
`/health/`, `/api/warehouse/map/`, `/api/pallets/`, `/api/pallets/<id>/unload/`, `/api/shuttle/`, `/api/dashboard/stats/`, `/api/dashboard/history/`, `/api/users/`.

`seed_demo` is idempotent. For local convenience only, if EVAL passwords are not supplied it uses `LocalDemoPass123!` for all three local demo accounts. Never use this fallback for hosted accounts. Hosted credentials must be distinct, random and supplied through environment variables.

Local evaluation uses SQLite (`SQLITE_PATH`). Hosted deployment may use PostgreSQL through `DATABASE_URL`.
