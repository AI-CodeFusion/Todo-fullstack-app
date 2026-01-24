# Quickstart Guide: Task Management UI

## Prerequisites

- Node.js 18+ installed
- npm or yarn package manager
- Access to backend API (separate setup required)

## Setup Instructions

### 1. Clone and Navigate to Project
```bash
git clone <repository-url>
cd frontend
```

### 2. Install Dependencies
```bash
npm install
# or
yarn install
```

### 3. Environment Configuration
Create a `.env.local` file in the project root with the following variables:

```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api
NEXT_PUBLIC_JWT_SECRET=your-jwt-secret-key
```

### 4. Run Development Server
```bash
npm run dev
# or
yarn dev
```

The application will be available at `http://localhost:3000`

## Key Features Implementation

### Authentication Flow
1. User visits `/signup` or `/signin` page
2. Better Auth handles credential validation
3. JWT token is stored in browser's localStorage
4. Token is included in Authorization header for API requests

### Protected Routes
- Dashboard and task management pages are protected
- Unauthenticated users are redirected to signin page
- Implemented using custom auth provider and middleware

### Task Management
- View all tasks on dashboard
- Create new tasks with title, description, and due date
- Update task details
- Mark tasks as complete/incomplete
- Delete tasks

## Folder Structure Overview

```
frontend/
├── src/
│   ├── app/                    # Next.js App Router pages
│   │   ├── (auth)/            # Authentication pages
│   │   ├── dashboard/         # Main dashboard with tasks
│   │   ├── layout.tsx         # Root layout
│   │   └── page.tsx           # Home page
│   ├── components/            # Reusable UI components
│   │   ├── task/             # Task-specific components
│   │   ├── ui/               # Base UI components
│   │   └── auth/             # Authentication components
│   ├── lib/                  # Utility functions
│   │   ├── auth.ts           # Authentication helpers
│   │   └── api.ts            # API client
│   └── hooks/                # Custom React hooks
│       ├── use-auth.ts       # Authentication hook
│       └── use-tasks.ts      # Task management hook
```

## Common Commands

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint
- `npm run test` - Run tests

## API Integration

All API calls include the JWT token in the Authorization header:
```
Authorization: Bearer <token>
```

The `lib/api.ts` file contains the API client with:
- Request/response interceptors
- Automatic token inclusion
- Error handling
- Retry logic for failed requests