# Task Management Application - Frontend

This is the frontend for a task management application built with Next.js 16+, TypeScript, and Tailwind CSS. The application features user authentication, task management, and a responsive UI.

## Features

- User authentication (sign up, sign in, sign out)
- Task management (create, read, update, delete, mark as complete)
- Responsive design for desktop, tablet, and mobile
- JWT-based authentication
- Protected routes
- Form validation

## Tech Stack

- Next.js 16+ (App Router)
- TypeScript
- Tailwind CSS
- Better Auth
- React Hooks
- Custom UI components

## Getting Started

### Prerequisites

- Node.js 18+
- npm or yarn package manager

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   # or
   yarn install
   ```

3. Configure environment variables:
   Create a `.env.local` file in the project root with the following variables:
   ```env
   NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api
   NEXT_PUBLIC_JWT_SECRET=your-jwt-secret-key
   ```

4. Run the development server:
   ```bash
   npm run dev
   # or
   yarn dev
   ```

5. Open [http://localhost:3000](http://localhost:3000) with your browser to see the result.

## Project Structure

```
frontend/
├── src/
│   ├── app/                    # Next.js App Router pages
│   │   ├── (auth)/            # Authentication routes (signup, signin)
│   │   ├── dashboard/         # Protected dashboard route
│   │   ├── layout.tsx         # Root layout
│   │   └── page.tsx           # Home page
│   ├── components/            # Reusable UI components
│   │   ├── task/             # Task-specific components
│   │   ├── ui/               # Base UI components
│   │   └── auth/             # Authentication components
│   ├── lib/                  # Utilities and helper functions
│   │   ├── auth.ts           # Authentication utilities
│   │   ├── api.ts            # API client and request handlers
│   │   └── utils.ts          # General utility functions
│   ├── hooks/                # Custom React hooks
│   │   ├── use-auth.ts       # Authentication hook
│   │   └── use-tasks.ts      # Task management hook
│   └── styles/               # Global styles
│       └── globals.css
├── public/                   # Static assets
├── package.json
├── tsconfig.json
└── next.config.js
```

## Key Components

- **Authentication**: Managed through `AuthProvider` and `useAuth` hook
- **Task Management**: Handled by `useTasks` hook and associated components
- **UI Components**: Reusable components in the `components/ui` directory
- **Protected Routes**: Implemented with the `ProtectedRoute` component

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

## Learn More

To learn more about the technologies used in this project, take a look at the following resources:

- [Next.js Documentation](https://nextjs.org/docs) - learn about Next.js features and API.
- [Tailwind CSS Documentation](https://tailwindcss.com/docs) - learn about utility-first CSS framework.
- [TypeScript Documentation](https://www.typescriptlang.org/docs/) - learn about TypeScript.
- [Better Auth Documentation](https://better-auth.com/docs) - learn about the authentication library.

## Deployment

Check out the [Next.js deployment documentation](https://nextjs.org/docs/app/building-your-application/deploying) for more details on deploying your application.
