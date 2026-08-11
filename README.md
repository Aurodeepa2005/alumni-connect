# Alumni Connect

A platform connecting alumni with current students for mentorship and networking opportunities.

## Overview

Alumni Connect facilitates meaningful connections between alumni and students, enabling mentorship, career guidance, and professional networking.

## Features

- **Dual User Roles**: Separate registration for students and alumni
- **Admin Verification**: Alumni accounts require admin approval
- **JWT Authentication**: Secure token-based authentication
- **Email Notifications**: Automated email alerts for account verification
- **Role-based Access**: Different dashboards for students, alumni, and admins
- **Profile Management**: User profiles with verification status

## Tech Stack

### Backend
- Django 6.0.6
- Django REST Framework
- PostgreSQL (Neon Cloud)
- JWT Authentication

### Frontend
- Next.js 16.2.9
- TypeScript
- Tailwind CSS
- React Context API

## Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: .\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py create_admin
python manage.py runserver
```

Backend runs at: `http://localhost:8000`

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at: `http://localhost:3000`

## Default Admin Credentials

```
Email: admin@alumniconnect.com
Password: admin123
```

## Project Structure

```
alumni-connect/
├── backend/           # Django REST API
│   ├── apps/         # Django applications
│   ├── config/       # Django settings
│   └── manage.py
├── frontend/         # Next.js application
│   └── src/
│       ├── app/      # Pages and routes
│       ├── context/  # React Context
│       └── lib/      # API services
└── docker-compose.yml
```

## User Flow

1. **Student Registration**: Sign up → Instant access → View profile
2. **Alumni Registration**: Sign up → Wait for admin verification → Receive email → Login
3. **Admin**: Login → Verify/reject alumni → Manage users

## API Endpoints

- `POST /api/v1/auth/signup/student/` - Student signup
- `POST /api/v1/auth/signup/alumni/` - Alumni signup
- `POST /api/v1/auth/login/` - Login
- `GET /api/v1/auth/me/` - Current user
- `GET /api/v1/auth/admin/alumni/pending/` - Pending alumni (admin)
- `POST /api/v1/auth/admin/alumni/<id>/verify/` - Verify alumni (admin)

## Environment Configuration

### Backend `.env`
```env
# Database Configuration (Neon PostgreSQL Cloud)
DATABASE_URL=postgresql://your_user:your_password@your_host/your_db?sslmode=require

# Django Configuration
SECRET_KEY=your-secret-key
DEBUG=True

# Email Configuration
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### Frontend `.env.local`
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

## Documentation

- [Backend README](./backend/README.md) - Detailed backend documentation
- [Frontend README](./frontend/README.md) - Detailed frontend documentation

## Development

### Option 1: Using Docker (Backend only)

Terminal 1 (Backend with Docker):
```bash
docker-compose up -d backend
docker-compose logs -f backend
```

Terminal 2 (Frontend locally):
```bash
cd frontend
npm run dev
```

### Option 2: Running Both Locally

Terminal 1 (Backend):
```bash
cd backend
.\venv\Scripts\Activate.ps1  # Windows
# source venv/bin/activate    # Linux/Mac
python manage.py runserver
```

Terminal 2 (Frontend):
```bash
cd frontend
npm run dev
```

### Database

Using **Neon PostgreSQL** cloud database. No local database setup required.

### Docker Commands

```bash
# Start backend container
docker-compose up -d backend

# View logs
docker-compose logs -f backend

# Stop containers
docker-compose down

# Rebuild containers
docker-compose up -d --build backend
```

## License

MIT License

## Support

For issues or questions, please open an issue on GitHub.
