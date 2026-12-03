# Deployment — PythonAnywhere (free)

The shop runs as **one web app**: Django serves the API, the admin panel **and** the built Angular site, all on one address, for example `https://yourname.pythonanywhere.com`. The database is SQLite on PythonAnywhere's normal disk, so orders and uploads are kept between restarts.

**Free "Beginner" account limits:** 1 web app, 512 MB disk, 100 CPU-seconds per day, outbound internet only to an allow-list of sites. The web app stops after **1 month** unless you press **"Run until 1 month from today"** on the Web tab. That is enough for a course demo.

In the commands below, `$USER` is your PythonAnywhere username. The Bash console fills it in for you.

---

## 1. On your computer: build the frontend

Double-click **`build_frontend.bat`** in the project folder. It runs `npm run build` and creates **`frontend_build.zip`** in the project folder.

The file is git-ignored, so it is never committed. The production build uses `/api` instead of `127.0.0.1:8000` (see `src/frontend/src/environments/environment.prod.ts`).

Before you start, push the latest code to GitHub (`git push`): the server takes the code from there.

## 2. Create the account

1. Go to <https://www.pythonanywhere.com> and choose **Pricing & signup → Create a Beginner account**.
2. Your site address will be `https://<username>.pythonanywhere.com`.

## 3. Get the code and install it (Bash console)

**Dashboard → New console → Bash**, then paste the commands below block by block:

```bash
git clone https://github.com/adjansxzd/bis-autoshop.git
cd ~/bis-autoshop

# Python: use the newest version that the Web tab offers (3.10 or newer), the same one in step 5
python3.13 -m venv ~/.venvs/autoshop
source ~/.venvs/autoshop/bin/activate
pip install -r src/backend/requirements.txt
```

Create the server settings. This writes `~/bis-autoshop/.env` with a new random secret key:

```bash
cat > ~/bis-autoshop/.env <<EOF
DJANGO_DEBUG=0
DJANGO_SECRET_KEY=$(python -c "import secrets; print(secrets.token_urlsafe(50))")
DJANGO_ALLOWED_HOSTS=$USER.pythonanywhere.com
CSRF_TRUSTED_ORIGINS=https://$USER.pythonanywhere.com
CORS_ALLOWED_ORIGINS=https://$USER.pythonanywhere.com
HTTPS=1
EOF
```

Create the database, demo data and admin files:

```bash
cd ~/bis-autoshop/src/backend
python manage.py migrate
python manage.py seed
python manage.py collectstatic --noinput
```

**Change the demo passwords.** On a public site, anyone could otherwise sign in with `demo12345`. Keep the new passwords inside the team.

```bash
python manage.py changepassword admin
python manage.py changepassword manager
python manage.py changepassword customer
```

## 4. Upload the frontend

1. Open the **Files** tab and go to `/home/<username>/`.
2. Click **Upload a file** and choose `frontend_build.zip`.
3. In the Bash console, run:

```bash
mkdir -p ~/bis-autoshop/src/frontend/dist/frontend/browser
unzip -o ~/frontend_build.zip -d ~/bis-autoshop/src/frontend/dist/frontend/browser
```

## 5. Create the web app (Web tab)

1. **Add a new web app → Next → Manual configuration** (not "Django"). Pick the **same Python version** as in step 3.
2. **Virtualenv:** `/home/<username>/.venvs/autoshop`
3. **WSGI configuration file:** click the link, **delete everything** in that file, and paste:

   ```python
   import os
   import sys

   path = "/home/<username>/bis-autoshop/src/backend"   # <- your username
   if path not in sys.path:
       sys.path.insert(0, path)
   os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"

   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```

   Then click **Save**.
4. **Static files:** add two rows.

   | URL | Directory |
   |---|---|
   | `/static/` | `/home/<username>/bis-autoshop/src/backend/staticfiles` |
   | `/media/` | `/home/<username>/bis-autoshop/src/backend/media` |

5. **Security → Force HTTPS:** turn it **on**.
6. Press the green **Reload** button, then open `https://<username>.pythonanywhere.com`.

Check these pages:

| Address | Expected |
|---|---|
| `/` | The shop with parts and photos |
| `/admin/` | The admin panel login |
| `/api/docs/` | Swagger |

## 6. Sign in with Google on the server

1. In Google Cloud Console, open **APIs & Services → Credentials → OAuth client "AutoShop local"**.
2. Under **Authorized JavaScript origins**, add `https://<username>.pythonanywhere.com` and click **Save**. It can take a few minutes to start working.
3. The app is in **Testing** mode, so only the Google accounts listed under **Test users** can sign in. Add your teammates there.

Free accounts can only reach allow-listed sites. If Google sign-in fails on the server while everything else works, check the error log (Web tab → **Error log**). Normal username/password sign-in always works.

## 7. Update the server after new commits

```bash
cd ~/bis-autoshop && git pull
source ~/.venvs/autoshop/bin/activate
pip install -r src/backend/requirements.txt
cd src/backend && python manage.py migrate && python manage.py collectstatic --noinput
```

If the frontend changed: run `build_frontend.bat` again, upload the new zip, and repeat the `unzip` command from step 4.

Then press **Reload** on the Web tab.

## If something does not work

| Symptom | Fix |
|---|---|
| "Something went wrong :-(" page | Web tab → **Error log** (bottom lines). The most common causes are a wrong path in the WSGI file or a different Python version than the virtualenv. |
| `DisallowedHost` | `DJANGO_ALLOWED_HOSTS` in `.env` must be exactly `<username>.pythonanywhere.com`. Then press Reload. |
| "Set DJANGO_SECRET_KEY in production" | `.env` is missing or in the wrong folder. It must be `~/bis-autoshop/.env`. |
| Admin login: "CSRF verification failed" | `CSRF_TRUSTED_ORIGINS=https://<username>.pythonanywhere.com` in `.env`, then Reload. |
| `/` shows the API docs instead of the shop | The frontend is not unzipped into `src/frontend/dist/frontend/browser` (step 4). Then Reload. |
| Admin panel without styles | `python manage.py collectstatic --noinput` and the `/static/` mapping (step 5.4). |
| No 3D model / uploaded photos | The `/media/` mapping (step 5.4). |
