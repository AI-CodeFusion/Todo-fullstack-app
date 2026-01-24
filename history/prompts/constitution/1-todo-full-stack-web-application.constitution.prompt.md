---
id: 1
title: Todo Full-Stack Web Application Constitution
stage: constitution
date_iso: 2026-01-21
surface: agent
model: Qwen
feature: none
branch: main
user: user
command: /sp.constitution
labels:
  - constitution
  - todo-app
  - full-stack
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - .specify/memory/constitution.md
tests_yaml: []
---

# Prompt

```
/sp.constitution Project: Todo Full-Stack Web Application – Multi-user, Authenticated

Core principles:
- Security: Ensure user data is protected; authentication and authorization must be robust
- Accuracy: API endpoints must correctly handle CRUD operations and reflect user-specific data
- Clarity: Code and architecture must be understandable for reviewers and maintainers
- Reproducibility: Application behavior must be consistent across environments
- Responsiveness: Frontend UI must adapt to all screen sizes and provide smooth user experience

Key standards:
- Authentication: Implement signup/signin using Better Auth and JWT tokens
- API design: RESTful endpoints must follow the defined methods and routes
- Database: All user and task data must persist correctly in Neon Serverless PostgreSQL
- Frontend: Built with Next.js 16+ (App Router), fully responsive
- Backend: Python FastAPI with SQLModel ORM integration
- Security: JWT token verification for all protected API routes
- Error handling: API and frontend must gracefully handle invalid requests or server errors

Constraints:
- Tech stack strictly: Next.js 16+, FastAPI, SQLModel, Neon PostgreSQL, Better Auth
- Feature coverage: All 5 basic level features implemented
- JWT token expiration: Must be handled and tested
- Frontend-backend integration: Must use Authorization header for API requests

 Success criteria:
- Users can signup/signin and only access their own tasks
- CRUD API endpoints function correctly and securely
- JWT token verification works between frontend and backend
- Frontend UI is responsive and intuitive
- Data persists reliably in the Neon PostgreSQL database
```

# Response

The project constitution for the Todo Full-Stack Web Application has been successfully created with the following key elements:

## Core Principles
- Security: Ensuring user data protection and robust authentication/authorization
- Accuracy: Correct handling of CRUD operations and user-specific data
- Clarity: Understandable code and architecture for reviewers and maintainers
- Reproducibility: Consistent application behavior across environments
- Responsiveness: Fully responsive UI adapting to all screen sizes
- API Design: Proper RESTful endpoints with error handling

## Key Standards
- Authentication with Better Auth and JWT tokens
- Database persistence in Neon Serverless PostgreSQL
- Frontend built with Next.js 16+ (App Router)
- Backend using Python FastAPI with SQLModel ORM
- Proper error handling throughout

## Constraints
- Strict tech stack requirements
- Complete feature coverage
- Proper JWT token handling
- Correct frontend-backend integration

## Success Criteria
- Secure user authentication and data access
- Functional and secure CRUD API endpoints
- Seamless JWT token verification
- Responsive and intuitive UI
- Reliable data persistence

The constitution document is now stored at `.specify/memory/constitution.md` with version 1.0.0, ratified on 2026-01-21.

## Outcome

Successfully created the project constitution document that captures all specified principles, standards, constraints, and success criteria. The document serves as the authoritative guide for all development decisions in the Todo Full-Stack Web Application project.