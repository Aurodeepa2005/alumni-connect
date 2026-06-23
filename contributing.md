# Contributing to Alumni Connect

Welcome to the Alumni Connect development team! To keep our codebase clean, our environments consistent, and our collaboration smooth, please read and follow these guidelines.

---

## 1. Branching Strategy & Workflow

We use a feature-branch workflow. Please never commit directly to the `main` or `dev` branches.

| Branch | Purpose |
| :--- | :--- |
| `main` | Production-ready code. Commits here represent stable releases. |
| `dev` | The primary integration branch. All feature branches merge here first. |
| Feature Branches | Your daily workspace for building specific tasks or UI components. |

**Workflow:**

1. Pull the latest integration branch:
   ```bash
   git checkout dev && git pull origin dev
   ```
2. Create your workspace branch:
   ```bash
   git checkout -b your-feature-name
   ```
3. Commit often with descriptive messages.

---

## 2. Environment Setup

You can run the project either fully containerized (best for full-stack consistency) or locally (best for debugging the Python server).

### Option A: The Full Docker Way (Recommended)

Use this if you want the entire system (Database, API, and Client) running exactly as it will in production.

1. Ensure Docker Desktop is running.
2. At the root of the repository, run:
   ```bash
   docker compose up -d
   ```
3. Access the running services:

   | Service | URL |
   | :--- | :--- |
   | User Interface (Next.js) | `http://localhost:3000` |
   | API Server (Django) | `http://localhost:8000` |
   | Database (PostgreSQL) | `localhost:5432` |

4. **Connecting the UI to the API:** The Next.js client is already configured via Docker networking to communicate with the Django server. Ensure your client's `.env` file contains:
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1/
   ```

---

### Option B: Running the API Server Locally

If you are developing the core Python logic and prefer native IDE debugging and auto-completion, run the database in Docker and the server on your local machine.

1. **Start only the database:**
   ```bash
   docker compose up -d db
   ```

2. **Set up your Python environment:** Navigate into the API server directory and create a virtual environment:
   ```bash
   cd [api_directory_name]
   python -m venv .venv

   # Activate on Windows:
   .venv\Scripts\activate

   # Activate on Mac/Linux:
   source .venv/bin/activate

   pip install -r requirements.txt
   ```

3. **Configure the database connection:** Ensure your local `.env` file points to the local database port:
   ```env
   DB_HOST=localhost
   ```

4. **Run the server:**
   ```bash
   python manage.py runserver
   ```

---

## 3. Managing the Server

### Starting the server

If the containers already exist (i.e. you've run `docker compose up` before), you don't need to rebuild — just start them:

```bash
docker compose start
```

To start a specific service only (e.g. just the database):

```bash
docker compose start db
```

### Stopping the server temporarily

This pauses all running containers without removing them. Your data and state are preserved and they can be resumed instantly:

```bash
docker compose stop
```

To stop a specific service only:

```bash
docker compose stop backend
```

### Stopping the server permanently

This stops and removes all containers and networks created by Compose. Use this when you're done with the project or want a clean slate:

```bash
docker compose down
```

To also delete the database volume (all stored data will be lost — use with caution):

```bash
docker compose down -v
```

### Quick reference

| Action | Command |
| :--- | :--- |
| Start existing containers | `docker compose start` |
| Stop containers (keep data) | `docker compose stop` |
| Stop & remove containers | `docker compose down` |
| Stop & remove everything incl. data | `docker compose down -v` |

---

## 4. Migrations

Run these commands whenever you create or modify a Django model. Always run both steps in order — `makemigrations` generates the migration file, `migrate` applies it to the database.

### With Docker

```bash
# Generate migration files from model changes
docker compose exec backend python manage.py makemigrations

# Apply all pending migrations to the database
docker compose exec backend python manage.py migrate
```

To target a specific app:

```bash
docker compose exec backend python manage.py makemigrations <app_name>
docker compose exec backend python manage.py migrate <app_name>
```

To check what migrations are pending without applying them:

```bash
docker compose exec backend python manage.py showmigrations
```

### Without Docker (local server)

Make sure your virtual environment is activated and `DB_HOST=localhost` is set in your `.env`, then run from inside the backend directory:

```bash
python manage.py makemigrations

python manage.py migrate
```

To target a specific app:

```bash
python manage.py makemigrations <app_name>
python manage.py migrate <app_name>
```

To check pending migrations:

```bash
python manage.py showmigrations
```

> **Important:** Always commit your migration files to version control alongside the model changes that produced them. Never edit migration files by hand unless you know exactly what you are doing.

---

## 5. Creating a New Django App

Django projects are organised into apps. When adding a significant new feature (e.g. `events`, `profiles`, `notifications`), create a dedicated app rather than adding logic to an existing one.

### With Docker

```bash
docker compose exec backend python manage.py startapp <app_name>
```

### Without Docker (local server)

From inside the backend directory with your virtual environment activated:

```bash
python manage.py startapp <app_name>
```

### After creating an app

Regardless of which method you used, you must register the new app before Django will recognise it:

1. Open `settings.py` and add the app to `INSTALLED_APPS`:
   ```python
   INSTALLED_APPS = [
       # ...existing apps...
       '<app_name>',
   ]
   ```

2. Create your models in `<app_name>/models.py`, then generate and apply migrations:
   ```bash
   # With Docker
   docker compose exec backend python manage.py makemigrations <app_name>
   docker compose exec backend python manage.py migrate

   # Without Docker
   python manage.py makemigrations <app_name>
   python manage.py migrate
   ```

3. Register your URLs in `apps/<app_name>/urls.py` and then add your app to `apps/api_urls.py`:

   **`apps/api_urls.py`** is the central URL registry for all apps. Open it and add your app's path, following the existing pattern:
   ```python
   from django.urls import path, include

   urlpatterns = [
       path('users/', include('apps.users.urls')),
       # Add your new app below:
       path('<app_name>/', include('apps.<app_name>.urls')),
   ]
   ```

   > The main `urls.py` already points `api/v1/` to `apps.api_urls`, so your new route will automatically be available at `http://localhost:8000/api/v1/<app_name>/`.