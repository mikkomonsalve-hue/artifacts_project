# Artifact Vault

A Django-based artifact management app.

## Deployment Ready

This project is now prepared for web deployment with:
- `requirements.txt` generated from the current environment
- `STATIC_ROOT` configured in `artifacts_project/settings.py`
- `ALLOWED_HOSTS` set to `['*']` for development network access
- `.gitignore` added to keep local files out of source control

## Local network access

Run the site locally and allow other devices on the same network to access it:

```bash
python manage.py runserver 0.0.0.0:8000
```

Then visit from another device using:

```text
http://<your-pc-ip>:8000
```

## Web deployment

To publish the app so anyone can access it on the internet, use a hosting service such as:
- Render
- Railway
- PythonAnywhere
- DigitalOcean App Platform
- Heroku

Typical deployment steps:

1. Push the repo to GitHub.
2. Create a new app on your chosen host.
3. Point it at this repository.
4. Configure build/deploy commands:
   - `pip install -r requirements.txt`
   - `python manage.py migrate`
   - `python manage.py collectstatic --noinput`
5. Set production environment variables:
   - `DJANGO_SECRET_KEY`
   - `DEBUG=False`
   - `ALLOWED_HOSTS` with your domain or host

## Notes

- `db.sqlite3` is included for development but should usually be replaced with PostgreSQL or another production database.
- For secure public deployment, change the secret key and disable `DEBUG`.
