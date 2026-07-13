# Alumni Connect - Frontend

Next.js frontend application for the Alumni Connect platform.

## Tech Stack

- **Framework**: Next.js 16.2.9 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **State Management**: React Context API
- **HTTP Client**: Axios

## Prerequisites

- Node.js 18+
- npm or yarn

## Setup Instructions

### 1. Install Dependencies

```bash
npm install
```

### 2. Configure Environment Variables

Create a `.env.local` file in the `frontend/` directory:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

### 3. Start Development Server

```bash
npm run dev
```

Application will run at: `http://localhost:3000`

## Available Scripts

```bash
npm run dev          # Start development server
npm run build        # Build for production
npm run start        # Start production server
npm run lint         # Run ESLint
```

## Project Structure

```
frontend/
├── src/
│   ├── app/
│   │   ├── admin/         # Admin dashboard
│   │   ├── login/         # Login page
│   │   ├── signup/        # Signup page
│   │   ├── profile/       # User profile page
│   │   ├── layout.tsx     # Root layout
│   │   ├── page.tsx       # Home page (redirects to signup)
│   │   └── globals.css    # Global styles
│   ├── context/
│   │   └── AuthContext.tsx   # Authentication context
│   └── lib/
│       ├── api.ts            # API client configuration
│       ├── auth.ts           # Auth service functions
│       └── adminService.ts   # Admin API calls
├── public/               # Static assets
├── package.json
└── next.config.ts
```

## Pages & Routes

### Public Routes

- `/` - Redirects to signup page
- `/signup` - User registration (Student/Alumni)
- `/login` - User login

### Protected Routes

- `/profile` - User profile dashboard
- `/admin` - Admin dashboard (admin only)

## Features

### Authentication System

- **Student Signup**: Instant account activation
- **Alumni Signup**: Requires admin verification
- **Login**: Role-based authentication with JWT
- **Auto-redirect**: 
  - Admin → `/admin`
  - Students/Alumni → `/profile`

### User Profile

Displays:
- Name and email
- Account role (Student/Alumni)
- Verification status
- Account status
- Member since date

### Admin Dashboard

Features:
- View pending alumni verifications
- Approve/reject alumni applications
- View all users
- Email notifications on verification

## Context & State Management

### AuthContext

Provides global authentication state:
- `user` - Current user object
- `loading` - Loading state
- `login(email, password)` - Login function
- `logout()` - Logout function

Usage:
```tsx
import { useAuth } from '@/context/AuthContext';

const { user, loading, login, logout } = useAuth();
```

## API Integration

### Auth Service

```typescript
// lib/auth.ts
authService.studentSignup(data)
authService.alumniSignup(data)
authService.login(email, password)
authService.getCurrentUser()
```

### Admin Service

```typescript
// lib/adminService.ts
adminService.getPendingAlumni()
adminService.getAllUsers()
adminService.verifyAlumni(userId)
adminService.rejectAlumni(userId)
```

## Styling

- **Tailwind CSS** for utility-first styling
- **Responsive design** for mobile/desktop
- **Color scheme**:
  - Students: Indigo
  - Alumni: Purple
  - Admin: Red accents

## Environment Variables

Required in `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

## Development Notes

- Uses Next.js App Router (not Pages Router)
- Client components marked with `'use client'`
- JWT tokens stored in localStorage
- Automatic token refresh on page load

## Common Issues

**Issue**: API connection errors
- Solution: Ensure backend is running on port 8000

**Issue**: Authentication not persisting
- Solution: Check localStorage for tokens

**Issue**: Port 3000 in use
- Solution: Next.js will automatically use port 3001

## Building for Production

```bash
# Build the application
npm run build

# Start production server
npm run start
```

## TypeScript Types

Key interfaces:

```typescript
interface User {
  id: number;
  email: string;
  first_name: string;
  last_name: string;
  role: 'student' | 'alumni' | 'admin';
  is_verified: boolean;
  is_active: boolean;
  created_at: string;
}

interface LoginResponse {
  user: User;
  tokens: {
    access: string;
    refresh: string;
  };
}
```

## Best Practices

- Use TypeScript for type safety
- Keep API calls in service files
- Use Context for global state
- Follow Next.js App Router conventions
- Maintain responsive design
