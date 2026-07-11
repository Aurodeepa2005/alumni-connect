# Alumni Connect - Backend

Django REST API backend for the Alumni Connect platform.

## Tech Stack

- **Framework**: Django 6.0.6
- **API**: Django REST Framework 3.17.1
- **Authentication**: JWT (djangorestframework-simplejwt)
- **Database**: PostgreSQL (Neon Cloud)
- **Email**: SMTP (Gmail)

## Prerequisites

- Python 3.10+
- pip
- Virtual environment (venv)

## Setup Instructions

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Virtual Environment

**Windows:**
```bash
.\venv\Scripts\Activate.ps1
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the `backend/` directory:

```env
# Database Configuration (Neon PostgreSQL Cloud)
DATABASE_URL=postgresql://your_user:your_password@your_host/your_db?sslmode=require

# Django Configuration
SECRET_KEY=your-secret-key-here
DEBUG=True

# Email Configuration
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

**Note**: The project uses Neon PostgreSQL cloud database. The DATABASE_URL should be in the format:
```
postgresql://username:password@host/database?sslmode=require
```

### 5. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Admin User

```bash
python manage.py create_admin
```

Default credentials:
- Email: `admin@alumniconnect.com`
- Password: `admin123`

### 7. Start Development Server

```bash
python manage.py runserver
```

Server will run at: `http://localhost:8000`

## API Endpoints

### Authentication

- `POST /api/v1/auth/signup/student/` - Student registration
- `POST /api/v1/auth/signup/alumni/` - Alumni registration (requires admin verification)
- `POST /api/v1/auth/login/` - Login (all user types)
- `POST /api/v1/auth/logout/` - Logout
- `GET /api/v1/auth/me/` - Get current user details

### Admin

- `GET /api/v1/auth/admin/alumni/pending/` - Get pending alumni verifications
- `POST /api/v1/auth/admin/alumni/<id>/verify/` - Verify alumni account
- `POST /api/v1/auth/admin/alumni/<id>/reject/` - Reject alumni application
- `GET /api/v1/auth/admin/users/` - Get all users

### Users

- `GET /api/v1/users/` - List users (authenticated)

## Project Structure

```
backend/
├── apps/
│   ├── authentication/     # Auth endpoints & admin views
│   ├── users/             # User model & serializers
│   ├── profiles/          # User profiles
│   ├── connections/       # Alumni-student connections
│   ├── chat/             # Messaging system
│   ├── feeds/            # News feeds
│   ├── mentorship/       # Mentorship program
│   └── notifications/    # Notification system
├── config/               # Django settings & URLs
├── manage.py
└── requirements.txt
```

## Database Configuration

The application uses **Neon PostgreSQL** cloud database. The connection is configured via `DATABASE_URL` environment variable.

### Connection String Format
```
postgresql://username:password@host/database?sslmode=require
```

### Fallback Configuration
If `DATABASE_URL` is not set, the app will use individual database environment variables:
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`

## Email Configuration

For Gmail SMTP:
1. Enable 2-factor authentication
2. Generate app-specific password
3. Add to `.env` file

## Development Notes

- Uses Neon PostgreSQL cloud database
- Database connection managed via `DATABASE_URL`
- Run migrations after any model changes
- Use `python manage.py shell` for testing

## Common Commands

```bash
# Create new Django app
python manage.py startapp app_name

# Make migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run tests
python manage.py test

# Django shell
python manage.py shell
```

## Troubleshooting

**Issue**: ModuleNotFoundError
- Solution: Ensure virtual environment is activated

**Issue**: Database connection errors
- Solution: Check `DATABASE_URL` in `.env` file
- Ensure SSL mode is set to `require`

**Issue**: Migration errors
- Solution: Run migrations: `python manage.py migrate`

**Issue**: Email not sending
- Solution: Check SMTP credentials in `.env` file
