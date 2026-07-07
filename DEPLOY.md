# ShuleLog — Deployment (server1, Ubuntu 22.04)

Port **8007** (8000–8006 occupied). Nginx + Gunicorn + Supervisor, MySQL, Redis DB 3.

## 1. MySQL
```sql
CREATE DATABASE shulelog CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'shulelog'@'localhost' IDENTIFIED BY '<password>';
GRANT ALL PRIVILEGES ON shulelog.* TO 'shulelog'@'localhost';
FLUSH PRIVILEGES;
```

## 2. Code + venv (venv inside the project, as usual)
```bash
cd /opt/myenv
git clone git@github.com:insookwa/shulelog.git
cd shulelog
python3 -m venv venv
venv/bin/pip install -r requirements.txt
cp .env.example .env && nano .env    # fill in SECRET_KEY, DB, hosts
```
**.env readability:** gunicorn runs as www-data. Either `chown www-data:www-data .env && chmod 640 .env`,
or (Ruhija lesson) move secrets into `environment=` in the supervisor conf.

## 3. Migrate, seed, static
```bash
export DJANGO_SETTINGS_MODULE=shulelog.settings.prod
venv/bin/python manage.py migrate
venv/bin/python manage.py seed_platform   # superadmin / shulelog@2026 (forced change on first login)
venv/bin/python manage.py collectstatic --noinput
chown -R www-data:www-data media staticfiles
```

## 4. Supervisor + Nginx + SSL
```bash
cp deploy/supervisor_shulelog.conf /etc/supervisor/conf.d/shulelog.conf
supervisorctl reread && supervisorctl update

cp deploy/nginx_shulelog.conf /etc/nginx/sites-available/shulelog
ln -s /etc/nginx/sites-available/shulelog /etc/nginx/sites-enabled/
nginx -t && systemctl reload nginx
certbot --nginx -d shulelog.niktecautomations.com
```
HTTPS is mandatory before Phase 4/5 — the phone-camera scan pages need it.

## 5. Update sequence (after git pull)
```bash
cd /opt/myenv/shulelog && git pull
venv/bin/python manage.py migrate
venv/bin/python manage.py collectstatic --noinput
supervisorctl restart shulelog shulelog_celery
```

## Adding shulelog.com later
Add the domain to `server_name`, to `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS` in .env,
update `SITE_DOMAIN`, run certbot for the new domain, restart. No code changes.
